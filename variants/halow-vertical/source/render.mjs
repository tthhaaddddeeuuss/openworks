// Rebuild the two 1400 × 860 illustrations from the actual sled STL.
// Rasterise Three.js triangles at 3× with a depth buffer. Add labels at 2×
// and write the PNG views at the same scale as the LoRa variants. No browser, GPU or network required.
import {assembly,T} from './scene.mjs';
import fs from 'node:fs';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const sharp=createRequire(import.meta.url)('sharp');
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
fs.mkdirSync('../images',{recursive:true});
const D=JSON.parse(fs.readFileSync('../models/dims.json'));
const stl=fs.readFileSync('../files/sled.stl','utf8');
const white='#fff',ink='#1d1d1f',orange='#ff7a1a';
const vec=(...a)=>new T.Vector3(...a);
const width=1400,height=860;

function project(scene,parts,cutaway){
  const n=vec(...(cutaway?[.62,.55,1]:parts?[1,.24,.63]:[.86,.43,1])).normalize();
  const right=vec(-1,0,0).cross(n).normalize(),up=n.clone().cross(right);
  const mid=new T.Box3().setFromObject(scene).getCenter(vec());
  function at(p){
    const d=p.clone().sub(mid),z=d.dot(n),scale=850/(850-z);
    return [d.dot(right)*scale,-d.dot(up)*scale,z]
  }
  let x0=1e5,y0=1e5,x1=-1e5,y1=-1e5;
  scene.traverse(m=>{
    if(!m.isMesh)return;
    const pos=m.geometry.attributes.position;
    for(let i=0;i<pos.count;i++){
      const [x,y]=at(vec().fromBufferAttribute(pos,i).applyMatrix4(m.matrixWorld));
      x0=Math.min(x0,x); x1=Math.max(x1,x); y0=Math.min(y0,y); y1=Math.max(y1,y)
    }
  });
  const k=Math.min(816/(x1-x0),674/(y1-y0));
  return {n,right,up,k,pr:p=>{
    const [x,y,z]=at(p);
    return [700+k*(x-(x1+x0)/2),444+k*(y-(y1+y0)/2),z*k]
  }}
}
async function render(scene,cam){
  const s=3,w=width*s,h=height*s,buf=new Uint8Array(w*h*3).fill(255),zbuf=new Float32Array(w*h).fill(-1e6);
  const light=cam.n.clone().multiplyScalar(.82).addScaledVector(cam.up,.8).addScaledVector(cam.right,-.45).normalize();
  const half=light.clone().add(cam.n).normalize();
  scene.traverse(m=>{
    if(!m.isMesh)return;
    const g=m.geometry,{position,normal}=g.attributes,idx=g.index;
    const rgb=m.material.color.clone().convertLinearToSRGB().toArray().map(c=>c*255);
    const pts=[];
    for(let i=0;i<position.count;i++){
      const [x,y,z]=cam.pr(vec().fromBufferAttribute(position,i).applyMatrix4(m.matrixWorld));
      const N=vec().fromBufferAttribute(normal,i).transformDirection(m.matrixWorld);
      const metal=m.material.metalness>.3;
      const diff=.47+.52*Math.max(0,N.dot(light))+.085*N.dot(cam.up);
      const spec=(metal?65:9)*Math.pow(Math.max(0,N.dot(half)),metal?16:26);
      pts.push([x*s,y*s,z*s,...rgb.map(c=>c*diff+spec)])
    }
    for(let j=0;j<(idx?idx.count:pts.length);j+=3){
      const a=pts[idx?idx.getX(j):j],b=pts[idx?idx.getX(j+1):j+1],c=pts[idx?idx.getX(j+2):j+2];
      const dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1],det=dx*ey-dy*ex;
      if(det>=-1e-8)continue;
      const x0=Math.ceil(Math.min(a[0],b[0],c[0])),x1=Math.max(a[0],b[0],c[0]);
      const y0=Math.ceil(Math.min(a[1],b[1],c[1])),y1=Math.max(a[1],b[1],c[1]);
      for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
        const u=((x-a[0])*ey-(y-a[1])*ex)/det,v=((y-a[1])*dx-(x-a[0])*dy)/det;
        if(u<0||v<0||u+v>1)continue;
        const pos=y*w+x,z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]);
        if(z<=zbuf[pos])continue;
        zbuf[pos]=z;
        for(let l=3;l<6;l++)buf[pos*3+l-3]=Math.min(255,a[l]+u*(b[l]-a[l])+v*(c[l]-a[l]));
      }
    }
  });
  // Small contact shadows on the visible surfaces.
  const offsets=[3,9,24,47].flatMap(r=>Array.from({length:10},(_,i)=>{
    const a=i*Math.PI/5+r;return [Math.round(r*Math.cos(a))+w*Math.round(r*Math.sin(a)),r]
  }));
  for(let i=0;i<zbuf.length;i++){
    if(zbuf[i]<-1e5)continue;
    let occlusion=0;
    for(const [off,r] of offsets){
      const delta=zbuf[i+off]-zbuf[i];
      if(delta>r*.92&&delta<130)occlusion+=Math.min(1,delta/r-0.92)
    }
    const factor=1-occlusion*.016;
    for(let c=0;c<3;c++)buf[3*i+c]*=factor
  }
  const bytes=await sharp(buf,{raw:{width:w,height:h,channels:3}})
    .extract({left:280*s,top:96*s,width:840*s,height:696*s})
    .resize(1680,1392).png().toBuffer();
  return '<image x="280" y="96" width="840" height="696" xlink:href="data:image/png;base64,'+bytes.toString('base64')+'"/>';
}

function label(x,y,t,size=14,color=ink,bold=false,anchor='start'){
  return '<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+color+'" font-weight="'+(bold?600:400)+'" text-anchor="'+anchor+'">'+t+'</text>'
}
function leader(cam,[side,cy,p,title,l1,l2,num]){
  const L=side==='L',start=L?275:1125,x=L?260:1140,anchor=L?'end':'start';
  const [u,v]=cam.pr(vec(...p)).map(q=>q.toFixed(1));
  const path='M'+start+' '+cy+'h'+(L?15:-15)+'L'+u+' '+v;
  let str='<path d="'+path+'" stroke="#fff" stroke-width="3" fill="none"/><path d="'+path+'" stroke="#1d1d1f" stroke-width="1.1" fill="none"/>';
  str+='<circle cx="'+u+'" cy="'+v+'" r="3" fill="#ff7a1a" stroke="#fff" stroke-width="1.2"/>';
  if(num){
    const cx=L?x-8:x+8;
    str+='<circle cx="'+cx+'" cy="'+(cy-18)+'" r="9" fill="#ff7a1a"/>'+label(cx,cy-14,num,12,white,true,'middle')
  }
  str+=label(x+(num?(L?-24:24):0),cy-13,title,15,ink,true,anchor);
  str+=label(x,cy+7,l1,14,ink,false,anchor)+label(x,cy+26,l2,14,ink,false,anchor);
  return str
}
const views=[
 ['01-sled','HaLow on one sled in the Hammond 1455N2201BK',
 'The two boards share the same 1.6 mm sheet. The battery end is on the left and the antenna end is on the right.',
 [['L',235,[33,63,29],'Waveshare UPS HAT (D)','USB output to the Pi. Keep','the unused pogo pins insulated.'],
  ['L',405,[68,45,13],'Two 21700 cells','Between the UPS and sled,','held by the original clips.'],
  ['L',575,[84,105,14],'Power lead','Right-angle USB-A to USB-C.','Restrain it at the tie holes.'],
  ['L',710,[96,65,1.6],'One flat sled','98.9 × 218 mm. Both long','edges slide in the case slots.'],
  ['R',168,[12,207,14],'868 MHz antenna lead','MMCX to the SMA bulkhead','in the top end plate.'],
  ['R',290,[52,144,29.4],'Gateworks GW16167','On the M.2 adapter and','Seeed WM1302 HAT.'],
  ['R',459,[66,187,24],'Raspberry Pi 4 Model B','USB and Ethernet face the','antenna end.'],
  ['R',633,[85,178,22],'Radio data lead','USB-A on the Pi to USB-C','on the WM1302 HAT.']]],
 ['02-parts','What it takes',
 'Exploded away from the same sled. Fit one set of four UPS posts. The other four holes allow a half-turn of the UPS.',
 [['L',162,[37,32,82],'UPS HAT (D)','The cells face the sled.','The electronics face out.',4],
  ['L',324,[58,39,34],'Two 21700 cells','Remove them before fitting','the board or the screws.',3],
  ['L',494,[71.5,17.5,19],'25 mm posts','Four M2.5 posts. Check the','gap to the cell holder.',2],
  ['L',704,[91,54,1.6],'Sled','One sheet of unclad FR-4','with no countersinks.',1],
  ['R',151,[49,142,82.5],'GW16167 and adapter','Fit the radio before you','seat the HAT.',8],
  ['R',292,[54,142,58],'WM1302 HAT','Keep the 40-pin socket and','11 mm standoffs.',7],
  ['R',449,[49,142,30],'Pi 4 Model B','Use all four mounting holes.','Fit the microSD first.',6],
  ['R',644,[71.5,173.5,5],'5 mm spacers','Four M2.5 screws run from','the rear into the HAT posts.',5]]],
 ['05-inside','Inside the stock 220 mm body',
  'The front wall, part of the near side and both end plates are cut away. The whole sled comes out through the battery end.',
  [['L',190,[0,55,33],'Hammond 1455N2201BK','Stock 103 × 53 mm section.','No change to the body length.'],
   ['L',392,[39,27,30],'Battery end','Release the cable slack before','pulling the sled out.'],
   ['L',632,[97.9,48,1.8],'Matching grooves','Check both edges with the','short gauge before fitting.'],
   ['R',185,[17,218,14],'Antenna end','Leave room for the SMA nut','and the coax bend.'],
   ['R',390,[45,194,22],'USB and Ethernet','21 mm from the PCB edge to','the end of the sled.'],
   ['R',602,[85,178,22],'Cable space','Keep plugs and strain relief','clear of the rails.']]]
];
for(const [id,title,sub,notes] of views){
  const parts=id.startsWith('02'),cutaway=id.startsWith('05'),scene=assembly(D,stl,parts,cutaway),cam=project(scene,parts,cutaway);
  let page='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1400" height="860" viewBox="0 0 1400 860"><rect width="1400" height="860" fill="white"/><g font-family="Helvetica,Arial,sans-serif">';
  page+=label(26,39,title,21,ink,true)+label(26,65,sub,14,'#55535a');
  page+=await render(scene,cam);
  page+=notes.map(n=>leader(cam,n)).join('');
  page+=label(26,842,cutaway?'Simplified profile for illustration. Use the manufacturer’s drawing and a sample for rail positions, corner channels and end fittings.':'The sled is drawn from its STL. Purchased parts, connector positions and cable paths are illustrative. Case and end plates omitted.',12,'#77757c')+'</g></svg>';
  await sharp(Buffer.from(page),{density:144}).png({compressionLevel:9}).toFile('../images/'+id+'.png')
}
