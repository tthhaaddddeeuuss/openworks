// Installed coordinates in mm, frame back at z=0. Only the imported sled is a
// manufacturing model. Connector locations and cables illustrate the interfaces.
import * as T from '../../../assets/mockups/lib/three-0.160.0/build/three.module.js';
export {T};
const V=(...a)=>new T.Vector3(...a);
const black=0x202126, plated=0xc9a860, steel=0xadb2b8, pcb=0x21734f, blue=0x22588e;
export function assembly(D,stl,parts=false,cutaway=false){
  const scene=new T.Scene(),group=name=>{const g=new T.Group(); g.name=name; scene.add(g); return g};
  const base=group('Sled'),pi=group('Pi'),hat=group('WM1302'),radio=group('GW16167'),
        ups=group('UPS'),batt=group('Cells'),fix=group('Fasteners'),cords=group('Leads');
  function add(g,geo,c,x=0,y=0,z=0){
    const metal=[steel,plated].includes(c);
    const m=new T.Mesh(geo,new T.MeshStandardMaterial({color:c,roughness:metal?.36:.58,metalness:metal?.45:.05}));
    m.position.set(x,y,z); g.add(m);return m
  }
  function box(g,c,x,y,z,w,l,h){return add(g,new T.BoxGeometry(w,l,h),c,x+w/2,y+l/2,z+h/2)}
  function drum(g,c,x,y,z,r,h,n=32,alongY=false){
    const shape=new T.CylinderGeometry(r,r,h,n);
    if(!alongY) shape.rotateX(Math.PI/2);
    return add(g,shape,c,x,y+(alongY?h/2:0),z+(alongY?0:h/2),0)
  }
  function wire(col,r,pts){
    const curve=new T.CatmullRomCurve3(pts.map(p=>V(...p)));
    add(cords,new T.TubeGeometry(curve,64,r,12,false),col);
  }
  function screw(g,x,y,z,r=2.2){
    drum(g,steel,x,y,z,r,1.3);
    drum(g,0x939698,x,y,z+1.3,r-.3,.2);
    for(const a of [0,Math.PI/2])box(g,0x41414a,x-1.25,y-.25,z+1.49,2.5,.5,.04).rotation.z=a
  }
  const X=D.centre,U=D.upsY,P=D.piY,B=D.sheet;
  const zu=B+D.upsPost,zp=B+D.piPost,zh=zp+1.6+D.hatPost;
  function board(g,col,z,len,start,holes){
    const a=X-28,b=start,x=a+56,y=b+len,r=3;
    const s=new T.Shape();
    s.moveTo(a+r,b); s.lineTo(x-r,b); s.quadraticCurveTo(x,b,x,b+r);
    s.lineTo(x,y-r); s.quadraticCurveTo(x,y,x-r,y); s.lineTo(a+r,y);
    s.quadraticCurveTo(a,y,a,y-r); s.lineTo(a,b+r); s.quadraticCurveTo(a,b,a+r,b);
    holes.forEach(([u,v])=>{const h=new T.Path();h.absarc(u,v,1.45,0,Math.PI*2);s.holes.push(h)});
    add(g,new T.ExtrudeGeometry(s,{depth:1.6,bevelEnabled:false,curveSegments:12}),col,0,0,z)
  }
  const geo=new T.BufferGeometry();
  const triangles=stl.match(/^\s*vertex .+$/gm).flatMap(row=>row.trim().split(/\s+/).slice(1).map(Number));
  geo.setAttribute('position',new T.Float32BufferAttribute(triangles,3));
  geo.computeVertexNormals();add(base,geo,0x3a3a3e);
  board(pi,pcb,zp,85,P,D.pi);board(hat,0x243b35,zh,65,P,D.pi);board(ups,blue,zu,85,U,D.ups);
  for(const [x,y] of D.pi){
    drum(fix,0xdedbd0,x,y,B,2.35,D.piPost);
    drum(pi,plated,x,y,zp+1.6,2.35,D.hatPost,6);
    screw(hat,x,y,zh+1.6);drum(base,steel,x,y,-1.8,2.35,1.8)
  }
  for(const [x,y] of D.ups){
    drum(fix,plated,x,y,B,2.25,D.upsPost);
    screw(ups,x,y,zu+1.6);drum(base,steel,x,y,-1.8,2.35,1.8)
  }
  function device(g,x,y,z,w,l,c=black,height=1.6){
    box(g,c,x,y,z,w,l,height);
    for(let i=0;i<Math.floor(l/1.35);i++)for(const d of [-.65,w])
      box(g,steel,x+d,y+.35+i*1.35,z,.65,.52,.45);
    drum(g,0x626267,x+1,y+1,z+height,.35,.04,10)
  }
  function passives(g,x,y,z,n){
    for(let i=0;i<n;i++){
      const u=x+i*2.35;
      box(g,steel,u,y,z,1.2,2.4,.74);
      box(g,i%3===0?0xab906c:0x353639,u-.01,y+.36,z+.05,1.22,1.68,.78)
    }
  }
  // Two holders below the UPS. The end blocks are mounting envelopes.
  for(const x of [36,58]){
    drum(batt,0x448476,x,U+7.5,zu-12.5,10.5,70,64,true);
    for(const y of [U+8,U+75]) drum(batt,0x35685d,x,y,zu-12.5,10.58,1.7,64,true);
    for(const y of [U+6.6,U+77.5]) drum(batt,steel,x,y,zu-12.5,8,.9,48,true);
    for(const y of [U+2.6,U+78.4]) box(batt,0x18191c,x-10.95,y,zu-23.8,21.9,4,23.8)
  }
  const a=zu+1.6;
  for(const [x,y,w,l] of [[27,29,9,10],[53,44,10,9],[26,56,8,7],[49,77,8,8],[40,48,5,6]])
    device(ups,x,y,a,w,l);
  for(const [x,y,n] of [[25,24,7],[44,23,9],[27,43,5],[49,38,7],[44,67,9],[28,88,9],[39,61,6],[67,34,2]]){
    passives(ups,x,y,a,n);passives(ups,x,y+3.1,a,n)
  }
  for(const [x,y] of [[37,30],[54,55],[28,69]]){
    box(ups,0x4c4e51,x,y,a,8.5,8.5,4.1);
    drum(ups,0x64666b,x+4.25,y+4.25,a+4.1,3.8,.12)
  }
  for(const y of [35,38,41,44,47,50]){
    drum(ups,0xe6e1d5,23,y,a,1.28,1);
    drum(ups,plated,23,y,a+1,1,6);
    drum(ups,plated,23,y,a+7,.56,2.5)
  }
  for(let i=0;i<4;i++)box(ups,0xdde8db,39+3*i,94,a,1.45,2,1.2);
  box(ups,black,44,14,a,10,5,4);box(ups,0x62636a,46,12,a+1,4,2,2);
  box(ups,steel,28,13,a,9,7,3.5);box(ups,black,28.6,12.9,a+.6,7.8,.2,2.3);
  box(ups,steel,61,77,a,15.4,14.4,7.2);
  for(const y of [79,87])box(ups,black,67,y,a+7.1,3,2,.2);
  // Pi plus header, USB-A and Ethernet blocks.
  const b=zp+1.6,c=zh+1.6;
  box(pi,black,20,119,b,5.1,50.8,11);
  for(const x of [21.25,23.8]) for(let i=0;i<20;i++)drum(hat,plated,x,120+i*2.54,c,.53,.85,10);
  device(pi,34,139,b,14,14,steel,2.5);
  for(const [x,w,net] of [[20,16,true],[39,14.5,false],[57,14.5,false]]){
    const h=net?13.5:16;
    box(pi,steel,x,178.5,b,w,20.5,h);
    for(const dy of [3,11]) box(pi,0x898c8e,x+3,179+dy,b+h,w-6,1.6,.1);
    box(pi,0xcacdd1,x-.2,198,b-.1,w+.4,1.1,h+.2);
    for(const oz of (net?[1.25]:[1.2,9])){
      box(pi,black,x+1,199.1,b+oz,w-2,.2,net?10.7:5.5);
      if(!net) box(pi,x<52?0x1b60ad:0x4a4b4d,x+1.7,199.3,b+oz+2,w-3.4,.25,1.6)
    }
  }
  for(const y of [119,135,149]) box(pi,steel,68,y,b,8.3,8.5,3.6);
  box(pi,black,65,161,b,11,7,6);
  for(const y of [120,127,148,157])passives(hat,28,y,c,4);
  device(hat,29,134,c,7,9);box(hat,steel,68,155,c,8,9,3.6);
  // Carrier and radio boards, connector, shield and retention screws.
  box(hat,black,37,115,c,32,8,5);box(radio,0x233d34,38,120,c+4,30,51,1.15);
  for(let i=0;i<23;i++)box(radio,plated,40+i*1.12,121,c+5.15,.62,3,.12);
  for(const x of [40.6,65.4])screw(radio,x,168,c+5.15);
  box(radio,0x1b5b40,42,131,c+6.6,22,30,.85);
  box(radio,steel,43.5,135,c+7.45,19,20,2.6);
  box(radio,0xd6d7d4,44,135.5,c+10.05,18,19,.15);
  passives(radio,44,125,c+5.15,8);passives(radio,43,156,c+7.45,5);
  drum(radio,plated,59,158,c+7.45,1.9,3.1);
  // Illustrative cable paths, excluded from the fit arithmetic.
  if(!parts){
    box(cords,black,76.4,77,a,10,14.4,7.2);box(cords,black,76.3,118,b-.6,10,11,5);
    wire(0x303135,1.8,[[83,90,a+3.6],[84,96,26],[84,105,14],[83,112,10],[83,120,10]]);
    box(cords,black,57,199.5,b+8.8,14,10,6);box(cords,black,76,154,c-.4,10,11,4.7);
    wire(0x2d2f35,1.65,[[68,205,20],[81,205,20],[85,201,20],[85,173,22],[83,163,24]]);
    wire(0x8e7041,.95,[[59,158,c+10],[55,161,34],[34,164,34],[14,170,22],[11,189,12],[12,210,14],[17,218,14]]);
  }
  if(parts){pi.position.z=20;hat.position.z=37;radio.position.z=53;ups.position.z=49;batt.position.z=20}
  if(cutaway){
    // Simplified open section. Sled is centred between the two 100 mm roots.
    // Cut away the front wall and the near side above the retaining lip.
    const shell=group('1455N cutaway'),x=(D.width-100)/2,y=(D.length-220)/2;
    const c=0x323236,r=0x44444a;
    box(shell,c,x-1.5,y,-8.65,103,220,1.65);
    box(shell,c,x-1.5,y,-7,1.5,220,49.7);
    box(shell,c,x+100,y,-7,1.5,220,10.3);
    for(const u of [x,x+97.5]){
      for(let i=0;i<(u===x?11:2);i++)box(shell,r,u,y,-1.7+3.5*i,2.5,220,1.5);
    }
    for(const u of [x+2.5,x+97.5]){
      drum(shell,c,u,y,-4.65,3.15,220,40,true);
      drum(shell,0x151519,u,y-.02,-4.65,1.6,220.04,40,true)
    }
  }
  scene.updateMatrixWorld(true);
  return scene
}
