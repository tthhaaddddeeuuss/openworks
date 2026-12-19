import {paths,ports,strip} from './routes.js';
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {loadSTL, loadHammond, fetchSTL, addLights, printMaterial} from '../lib/stl.js';

const canvas = document.querySelector('canvas'), message = document.querySelector('#msg');
const model = new URLSearchParams(location.search).get('model');
const file = name => new URL('../../files/tracker/' + name, import.meta.url);
const group = (...parts) => {const g = new THREE.Group(); if (parts.length) g.add(...parts); return g};
const v = (x,y,z) => new THREE.Vector3(x,y,z);
const at = (mesh,x=0,y=0,z=0) => {mesh.position.set(x,y,z); return mesh};
const loader = new GLTFLoader();
const glb = async name => {
  const item = (await loader.loadAsync('../models/' + name + '.glb')).scene;
  item.traverse(o => {
    if (!o.isMesh) return;
    o.material.side = THREE.DoubleSide;
    if (o.material.name.startsWith('silk')) {
      Object.assign(o.material, {polygonOffset:true, polygonOffsetFactor:-2, polygonOffsetUnits:-8});
    }
  });
  return item;
};
const finish = (color, metalness=.1, roughness=.5) =>
  new THREE.MeshStandardMaterial({color, metalness, roughness});
const mat = {
  print:printMaterial(), gold:finish(0xe4b14e,.38,.28), steel:finish(0xc9cdd5,.36,.33),
  ceramic:finish(0xfffaf0), dark:finish(0x1d1c20), pcb:finish(0x154938),
  chip:finish(0xb9a797), radome:finish(0x292a30,.18,.37), case:finish(0x26272b,.38,.4),
  screw:finish(0x414247,.46,.36), slot:finish(0x0a0a0c), cell:finish(0xadb7c4,.34)
};
const mesh = (geometry, material) => new THREE.Mesh(geometry,material);
const box = (w,h,d,m) => mesh(new THREE.BoxGeometry(w,h,d),m);
function cylinder(r, depth, material, top=r) {
  return mesh(new THREE.CylinderGeometry(top,r,depth,48).rotateX(Math.PI/2),material);
}

function annulus(r,bore,n=36) {
  const shape=new THREE.Shape(), hole=new THREE.Path();
  for(let i=0;i<=n;i++) {
    const t=i*Math.PI*2/n;
    shape[i?'lineTo':'moveTo'](r*Math.cos(t),r*Math.sin(t));
  }
  hole.absarc(0,0,bore,0,Math.PI*2,true);
  shape.holes.push(hole);
  return shape;
}

async function start() {
  const renderer = new THREE.WebGLRenderer({canvas,antialias:true,alpha:true});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  const scene = new THREE.Scene(), object = group();
  scene.add(object);
  addLights(scene);
  // A pair of soft reflections for the black anodised shell and plated jacks.
  const studio = document.createElement('canvas');
  studio.width = 512;
  studio.height = 256;
  const ctx = studio.getContext('2d');
  ctx.fillStyle = '#363942';
  ctx.fillRect(0,0,512,256);
  ctx.fillStyle = '#dbdfe7';
  ctx.fillRect(60,40,50,148);
  ctx.fillRect(290,30,85,110);
  ctx.fillRect(440,130,38,78);
  const env = new THREE.CanvasTexture(studio);
  env.mapping = THREE.EquirectangularReflectionMapping;
  env.colorSpace = THREE.SRGBColorSpace;
  scene.environment = env;
  const key = scene.children.find(o => o.isDirectionalLight);
  key.intensity = 1.65;
  key.position.set(-240,350,460);
  key.castShadow = true;
  key.shadow.mapSize.set(1024,1024);
  key.shadow.bias = -.00012;
  key.shadow.normalBias = .065;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const camera = new THREE.OrthographicCamera(-1,1,1,-1,.1,2200);
  camera.position.z = 700;
  const orbit = new OrbitControls(camera,canvas);
  const layout = await (await fetch(file('layout.json'))).json();
  const {pitch,thickness,screwX,screwY,seat,smaX} = layout;

  // One set of geometry for the downloadable STLs and the live views.
  async function part(name) {
    const geo = await fetchSTL(file(name+'.stl'));
    let start = 0;
    const materials = layout.groups[name].map(([key,faces],i) => {
      geo.addGroup(start,3*faces,i);
      start += 3*faces;
      return mat[key];
    });
    if (start !== geo.attributes.position.count) throw Error('Mesh and colour groups disagree');
    return mesh(geo,materials);
  }
  async function boards() {
    const [base,core,gnss,shield] = await Promise.all([
      glb('rak19007'), glb('rak4631'), part('rak12501'), part('rak4631_shield')
    ]);
    core.children.find(c => c.material.name === 'std_4').visible = false;
    core.add(shield);
    const standoff = layout.module[2];
    gnss.rotation.z = Math.PI;
    const g = group(base,at(core,56.96,20.447,standoff),at(gnss,...layout.module));
    const fixings=group();
    g.add(fixings);
    for (const [x,y,z] of [[13.8,2,standoff],[30.2,2,standoff],[13.8,28,standoff],
                          [30.2,28,standoff],[37.5,22.3,layout.module[2]]]) {
      fixings.add(at(group(at(cylinder(1.05,.55,mat.steel),0,0,.275),
        at(cylinder(.55,3,mat.steel),0,0,-1.5),at(box(1.3,.19,.04,mat.slot),0,0,.55),
        at(box(.19,1.3,.04,mat.slot),0,0,.55)),x,y,z));
    }
    return g;
  }
  const views = {};
  let tour;
  if (model === 'boards') {
    object.add(await boards());
    views.Stack = () => pose([.32,-.68,1],[0,1,0]);
    views.Overhead = () => pose([0,0,1],[0,1,0]);
    views.GNSS = () => pose([.15,-.5,1],[0,1,0],0,[39.25,11.5,2],30,19);
  } else if (model === 'plate') {
    const plate = await part('hammond1455J_tracker_top');
    plate.rotation.x = Math.PI;
    object.add(plate);
    views.Outside = () => pose([.27,-.8,1],[0,1,0]);
    views.Face = () => pose([0,0,1],[0,1,0]);
    views.Inside = () => pose([-.27,-.8,-1],[0,1,0]);
  } else {
    // Front elevation of the plate. X right, Y up, Z out. The exterior face
    // of the top plate is Z=0. The lower plate shares the LoRa print file.
    const [top,bottom,bezel,body,n,blade,usb,cap,sma,ts,sled,stack,plug] = await Promise.all([
      part('hammond1455J_tracker_top'),loadSTL('hammond1455J_endplate_D_blank.stl'),
      loadHammond('bezel'),loadHammond('extrusion_120mm'),glb('n_bulkhead'),glb('taoglas_TD95'),
      glb('cazn_E10'),glb('cazn_E10_cap'),part('sma_bulkhead'),part('taoglas_ts16'),
      loadSTL('hammond1455J_carrier_sled_RAK19007.stl'),boards(),glb('cazn_plug')
    ]);
    const flange = thickness + 1.4, mid = -60-flange;
    ts.material=ts.material.map(m=>Object.assign(m.clone(),{side:THREE.DoubleSide}));
    at(ts,smaX,0,seat);
    at(blade,-pitch);
    const enclosure = at(mesh(body,mat.case),0,0,mid);
    const ghost = mat.case.clone();
    Object.assign(ghost, {transparent:true,opacity:.115,side:THREE.DoubleSide,depthWrite:false});
    function end(plate) {
      plate.rotation.x = Math.PI;
      const frame=at(mesh(bezel,mat.dark),0,0,-flange), screws=group();
      for(const x of [-screwX,screwX]) for(const y of [-screwY,screwY]) {
        screws.add(at(group(at(cylinder(1.7,1.4,mat.screw,2.85),0,0,-.7),
          at(cylinder(1.68,11.3,mat.screw),0,0,-7.05),
          box(3.4,.48,.06,mat.slot),box(.48,3.4,.06,mat.slot)),x,y));
      }
      return {plate,frame,screws,all:group(plate,frame,screws)};
    }
    const front=end(top), back=end(mesh(bottom,mat.print));
    at(back.all,0,0,mid*2).rotation.y=Math.PI;

    // Separate the purchased fittings into installation order. Split the
    // reference SMA by the same triangle groups as the downloadable mesh.
    usb.children[5].material.color.setHex(0x19191b);
    const split=(item,...ids)=>group(...ids.map(i=>item.children[i].clone()));
    const jack=at(split(n,0,3,4,5),-pitch), washer=at(split(n,2),-pitch), nut=at(split(n,1),-pitch);
    const port=split(usb,0,1,3,4,5), lock=split(usb,2);
    const ring=split(cap,2), lid=split(cap,0,1), strap=split(cap,3);
    const cover=group(ring,lid,strap);
    cover.rotation.z=-Math.PI/2;
    const smaPart=(...indices)=>at(group(...indices.map(i=>{
      const g=new THREE.BufferGeometry(), {start,count}=sma.geometry.groups[i];
      for(const [name,attr] of Object.entries(sma.geometry.attributes))
        g.setAttribute(name,new THREE.BufferAttribute(attr.array.slice(3*start,3*(start+count)),3));
      return mesh(g,sma.material[i]);
    })),smaX);
    const rf=smaPart(0,3,4), rfWasher=smaPart(1), rfNut=smaPart(2);
    const panel=group(front.all,jack,washer,nut,port,lock,cover,rf,rfWasher,rfNut);

    // From base PCB and printed-sled coordinates into the panel frame.
    stack.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(v(0,0,-1),v(-1,0,0),v(0,1,0)));
    const tray = mesh(sled,mat.print);
    tray.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(v(0,0,1),v(-1,0,0),v(0,-1,0)));
    at(stack,15,2.062,mid+5);
    at(tray,0,-.938,mid-59);
    const cell=at(group(box(40,8,60,mat.cell),at(box(38,7.85,4,finish(0xd99823)),0,0,28.2)),0,-6.938,mid-26);
    const spacers=group(), screws=group(), nuts=group();
    const holes=[[11,-63.4],[-11,-63.4],[11,-115.4],[-13,-117.4]];
    for (const [x,z] of holes) {
      const spacer=mesh(new THREE.ExtrudeGeometry(annulus(2.5,1.35),{depth:3,bevelEnabled:false}),mat.ceramic);
      at(spacer,x,-.938,z).rotation.x=-Math.PI/2;
      spacers.add(spacer);
      const fixing=group(at(cylinder(2.4,1.4,mat.steel,1.25),0,0,.7),at(cylinder(1.25,6.6,mat.steel),0,0,4.7),
        box(2.8,.4,.06,mat.slot),box(.4,2.8,.06,mat.slot));
      at(fixing,x,-2.938,z).rotation.x=-Math.PI/2;
      screws.add(fixing);
      const nut=mesh(new THREE.ExtrudeGeometry(annulus(2.885,1.3,6),{depth:2,bevelEnabled:false}),mat.steel);
      at(nut,x,3.092,z).rotation.x=-Math.PI/2;
      nuts.add(nut);
    }
    const hardware=group(spacers,screws,nuts);
    const patch=at(group(box(29,8,.6,mat.pcb), at(box(25,1.1,.08,mat.gold),0,2.7,.32),
      at(box(1.6,4,.08,mat.gold),12,.7,.32)),0,5.6,-125.5);
    const jst=at(box(4.5,3.1,3.35,mat.ceramic),-11.75,7.95,-67.9);
    // Insulated two-pin extension, accessible at the open bottom end.
    const linkA=at(group(box(6,5,6.6,mat.ceramic),at(box(4,1.3,3,mat.ceramic),0,2.6,0)),-26,4.35,-114);
    const linkB=at(group(box(6,4.7,6.4,mat.ceramic),at(box(4.5,1.1,3,mat.dark),0,2.55,0)),-20,4.35,-114);
    const plugs={USB:at(plug,...ports.USB)};
    for(const k of ['LoRa','GNSS','BLE']) {
      const contact=group(at(cylinder(1.24,1.24,mat.gold),0,0,.62),at(cylinder(.97,.22,mat.steel),0,0,1.34));
      contact.rotation.x=-Math.PI/2;
      plugs[k]=at(contact,...ports[k]);
    }
    const harness=group(...Object.values(plugs));
    const tones={LoRa:0x079ff4,GNSS:0xd54dce,USB:0xf5a01b,BLE:0x737882,red:0xe32f34,black:0x202126,redExt:0xe32f34,blackExt:0x202126};
    const leads={};
    for (const [name,color] of Object.entries(tones)) {
      const m=finish(color,.13,.43);
      m.side=THREE.DoubleSide;
      leads[name]=mesh(new THREE.BufferGeometry(),m);
      harness.add(leads[name]);
    }
    object.add(panel,blade,ts,enclosure,stack,tray,hardware,cell,back.all,harness,jst,patch,linkA,linkB);
    const guides=group();
    object.add(guides);
    const dash=new THREE.LineDashedMaterial({color:0x3878aa,dashSize:1.55,gapSize:1.05});
    function guide(x,y,z,dx,dy,dz) {
      const geo=new THREE.BufferGeometry().setFromPoints([v(x,y,z),v(x+dx,y+dy,z+dz)]);
      guides.add(new THREE.Line(geo,dash).computeLineDistances());
    }
    function clearGuides(){
      for(const line of guides.children)line.geometry.dispose();
      guides.clear();
    }
    const rest=new Map();
    object.traverse(o=>rest.set(o,o.position.clone()));
    function move(item,x,y,z){item.position.copy(rest.get(item)).add(v(x,y,z))}
    function shell(translucent){
      enclosure.material=translucent?ghost:mat.case;
      enclosure.castShadow=enclosure.receiveShadow=!translucent;
    }
    function place(step=0,f=0,focus='All'){
      const assembly=step!==0, lift=step===5?7*f:0, pull=step===5?8*f:0;
      const slide=step===6?99*f:0, rear=step===8?36*f:0;
      const drop=step===3?19*f:0, battery=step===5?f:0;
      const gap=step===8?f:assembly?1:0;
      panel.visible=!assembly||step>=4;
      front.screws.visible=!assembly||step>=7;
      front.frame.visible=!assembly||step>=5;
      back.all.visible=!assembly||step===8;
      patch.visible=!assembly||step>=6||(step===5&&focus==='All');
      enclosure.visible=!assembly||step>=6;
      blade.visible=!assembly||step>=7;
      ts.visible=!assembly||step>=7;
      shell(step===6||step===8);
      stack.visible=step!==4;
      tray.visible=hardware.visible=step!==1&&step!==4;
      cell.visible=jst.visible=!assembly||step===3||step>=5;
      harness.visible=cell.visible;
      linkA.visible=cell.visible&&(step!==5||focus==='All');
      linkB.visible=jst.visible=linkA.visible&&step!==3;
      move(linkA,-2.5*gap,0,0);
      move(linkB,2.5*gap,0,0);
      const [base,core,gnss,fixings]=stack.children;
      const up=step===1?f:0, mount=step===2?f:0, plate=step===4?f:0;
      move(core,0,0,14*up);
      move(gnss,0,0,14*up);
      move(fixings,0,0,25*up);
      move(stack,0,24*mount,0);
      move(nuts,0,38*mount,0);
      move(spacers,0,10*mount,0);
      move(screws,0,-23*mount,0);
      move(cell,0,-drop,0);
      move(jst,0,6*battery,0);
      for(const o of [jack,port,rf])move(o,0,0,-26*plate);
      for(const o of [washer,ring,rfWasher])move(o,0,0,11*plate);
      for(const o of [nut,lock,rfNut])move(o,0,0,22*plate);
      move(lid,0,0,34*plate);
      // The short moulded tether is omitted while its ends are separated.
      strap.visible=plate<.01;
      move(enclosure,0,0,-slide);
      move(blade,0,0,step===7?30*f:0);
      move(front.screws,0,0,step===7?23*f:0);
      move(ts,0,0,step===7?33*f:0);
      move(back.plate,0,0,rear);
      move(back.frame,0,0,rear*11/36);
      move(back.screws,0,0,rear*68/36);
      move(patch,0,0,-rear);
      for(const [k,item] of Object.entries(plugs)){
        item.visible=step!==3&&(step!==5||focus==='All'||focus===k);
        move(item,0,k==='USB'?0:lift,k==='USB'?pull:0);
      }
      if(harness.visible) {
        const curves=paths({lift,pull,cell:drop,battery,rear,smaX,gap});
        for(const [k,line] of Object.entries(leads)){
          const power=!(k in plugs);
          line.visible=power?(k.endsWith('Ext')?linkB:linkA).visible:plugs[k].visible;
          if(!line.visible)continue;
          line.geometry.dispose();
          line.geometry=k==='USB'?strip(curves[k],6,.25):
            new THREE.TubeGeometry(curves[k],128,power ? .39 : k==='BLE' ? .49 : .68,12,false);
        }
      }
      clearGuides();
      if(f<.01)return;
      if(step===1)for(const o of fixings.children)guide(15-o.position.y,4.64,-59.4-o.position.x,0,25*f,0);
      if(step===2)for(const [x,z] of holes)guide(x,-2.94-23*f,z,0,6+61*f,0);
      if(step===3)for(const x of [-16,16])for(const z of [-66,-114])guide(x,-3,z,0,-drop,0);
      if(step===4)for(const x of [-pitch,0,smaX])guide(x,0,-26*f,0,0,(x===0?66:50)*f);
      if(step===5&&focus==='All')guide(-11.75,8,-67.9,0,6*f,0);
      if(step===5)for(const [k,p] of Object.entries(ports)) {
        if(plugs[k].visible)guide(...p,0,k==='USB'?0:lift,k==='USB'?pull:0);
      }
      if(step===6){
        for(const x of [-36,36])guide(x,-2,-123,0,0,-slide);

      }
      if(step===7||step===8){
        for(const x of [-screwX,screwX])for(const y of [-screwY,screwY])
          guide(x,y,step===7?0:mid*2,0,0,step===7?23*f:-rear*68/36);
        if(step===7){
          guide(smaX,0,7,0,0,33*f);
          guide(-pitch,0,12,0,0,30*f);
        }else guide(-25.5,4.35,-114,5,0,0);
      }
    }
    if(model==='assembly'){
      const {assembly}=await import('./assembly.js');
      tour=assembly({object,camera,canvas,place,pose,draw});
      views.Guide=tour.reset;
    }else{
      place();
      function show({mated=true,inside=false,xray=false}={}) {
        blade.visible=ts.visible=lid.visible=strap.visible=mated;
        enclosure.visible=!inside;
        shell(xray);
      }
      views.Radio = () => {
        show();
        const wide = canvas.clientWidth > canvas.clientHeight;
        pose([.48,-1,.66],[0,0,1],wide ? -53 : -18);
      };
      views['Top end'] = () => {
        show();
        pose([.48,-1,.85],[0,0,1],-18,[0,0,16],97,129);
      };
      views.Sockets = () => {
        show({mated:false});
        pose([-.16,-.25,1],[0,1,0],0,[0,0,2],55,98);
      };
      views['X-ray'] = () => {
        show({xray:true});
        pose([.15,1,.32],[1,0,0],-8,[0,0,-53],109,180);
      };
      views.Inside = () => {
        show({inside:true,mated:false});
        pose([0,1,.42],[1,0,0]);
      };
    }
  }

  // Orient the model for each preset, keeping the orbit axes stable. Fit the
  // projected part bounds in both dimensions, including narrow mobile screens.
  function pose(direction,up,roll=0,focus=null,height=0,width=0) {
    const z = v(...direction).normalize(), x = v(...up).cross(z).normalize(), y = z.clone().cross(x);
    object.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z)).invert();
    object.rotateOnWorldAxis(v(0,0,1),THREE.MathUtils.degToRad(roll));
    object.position.set(0,0,0);
    object.updateMatrixWorld(true);
    const bounds = new THREE.Box3();
    object.traverseVisible(o => {
      if (!o.isMesh) return;
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      bounds.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld));
    });
    const center = focus ? v(...focus).applyQuaternion(object.quaternion) : bounds.getCenter(v());
    object.position.copy(center.negate());
    const size = bounds.getSize(v()), aspect = canvas.clientWidth / canvas.clientHeight;
    const h = Math.max(height || size.y*1.1,(width || size.x*1.1)/aspect);
    const extent = Math.max(size.x,size.y,size.z)*.65;
    Object.assign(key.shadow.camera,{top:extent,bottom:-extent,left:-extent,right:extent,near:250,far:1000});
    key.shadow.camera.updateProjectionMatrix();
    Object.assign(camera,{top:h/2,bottom:-h/2,left:-h*aspect/2,right:h*aspect/2,zoom:1});
    camera.position.set(0,0,700);
    orbit.target.set(0,0,0);
    camera.updateProjectionMatrix();
    orbit.update();
    draw();
  }
  object.traverse(o => {
    if (o.isMesh) o.castShadow = o.receiveShadow = true;
  });
  function draw(){renderer.render(scene,camera);tour?.labels()}
  let active = Object.keys(views)[0];
  const nav = document.querySelector('#views');
  function select(key) {
    active = key;
    for (const btn of nav.children) btn.setAttribute('aria-pressed',String(btn.textContent===key));
    views[key]();
  }
  for (const key of tour?[]:Object.keys(views)) {
    const button = document.createElement('button');
    button.textContent = key;
    button.onclick = () => select(key);
    nav.appendChild(button);
  }
  document.querySelector('#reset').onclick = () => select(active);
  orbit.minZoom = .3;
  orbit.maxZoom = 15;
  orbit.addEventListener('change',draw);
  new ResizeObserver(() => {
    const {clientWidth:w,clientHeight:h} = canvas;
    if (!w || !h) return;
    renderer.setSize(w,h,false);
    select(active);
    message.remove();
  }).observe(canvas);
}
start().catch(e => {
  const still = new Image();
  const step = Number(new URLSearchParams(location.search).get('step'))||1;
  const name = model==='assembly' ? 'step-'+step : ['boards','plate'].includes(model) ? model : 'radio';
  still.src = '../../images/tracker/' + name + '.jpg';
  still.alt = canvas.getAttribute('aria-label').split('.')[0].replace('Interactive','Static');
  still.style.cssText = 'height:100%;width:100%;object-fit:contain;min-height:0';
  canvas.replaceWith(still);
  document.querySelector('#reset').remove();
  message.textContent = 'Showing a still image. The interactive view requires WebGL.';
  message.style.cssText = 'top:auto;font-size:12px;background:#fffd;padding:.4em';
  console.error(e);
});
