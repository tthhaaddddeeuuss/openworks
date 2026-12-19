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
  const {pitch,thickness,screwX,screwY,seat} = layout;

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
    for (const [x,y,z] of [[13.8,2,standoff],[30.2,2,standoff],[13.8,28,standoff],
                          [30.2,28,standoff],[37.5,22.3,layout.module[2]]]) {
      g.add(at(cylinder(1.05,.55,mat.steel),x,y,z+.275),
            at(box(1.3,.19,.04,mat.slot),x,y,z+.55));
    }
    return g;
  }
  const views = {};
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
    const [top,bottom,bezel,body,n,blade,usb,cap,sma,q23,sled,stack] = await Promise.all([
      part('hammond1455J_tracker_top'),loadSTL('hammond1455J_endplate_D_blank.stl'),
      loadHammond('bezel'),loadHammond('extrusion_120mm'),glb('n_bulkhead'),glb('taoglas_TD95'),
      glb('cazn_E10'),glb('cazn_E10_cap'),part('sma_bulkhead'),part('waveshare_q23'),
      loadSTL('hammond1455J_carrier_sled_RAK19007.stl'),boards()
    ]);
    const flange = thickness + 1.4, mid = -60-flange;
    function end(plate) {
      plate.rotation.x = Math.PI;
      const end = group(plate,at(mesh(bezel,mat.dark),0,0,-flange));
      for (const x of [-screwX,screwX]) for (const y of [-screwY,screwY]) {
        end.add(at(cylinder(1.75,1.4,mat.screw,2.8),x,y,-.7),
                at(box(3.4,.48,.06,mat.slot),x,y),at(box(.48,3.4,.06,mat.slot),x,y));
      }
      return end;
    }
    const rear = at(end(mesh(bottom,mat.print)),0,0,mid*2);
    rear.rotation.y = Math.PI;
    const enclosure = at(mesh(body,mat.case),0,0,mid);
    const ghost = mat.case.clone();
    Object.assign(ghost, {transparent:true,opacity:.16,side:THREE.DoubleSide,depthWrite:false});
    // Point the flexible loop out over the edge rather than through the Q23.
    cap.rotation.z = -Math.PI/2;
    // Enhance the contrast inside the USB-C recess.
    usb.children[5].material.color.setHex(0x19191b);
    const panel = group(end(top),at(n,-pitch),usb,at(sma,pitch),cap);
    const antennas = group(at(blade,-pitch),at(q23,pitch,0,seat));
    // Same datums as the LoRa carrier. Base X goes down the case, USB towards the panel.
    stack.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(v(0,0,-1),v(-1,0,0),v(0,1,0)));
    const tray = mesh(sled,mat.print);
    tray.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(v(0,0,1),v(-1,0,0),v(0,-1,0)));
    const carrier = group(at(stack,15,2.062,mid+5),at(tray,0,-.938,mid-59),
                          at(box(40,8,60,mat.cell),0,-6.938,mid-26));
    for (const [x,z] of [[11,1],[-11,1],[11,-51],[-13,-53]]) {
      const spacer = at(cylinder(2.5,3,mat.ceramic),x,.562,mid+z);
      spacer.rotation.x = Math.PI/2;
      carrier.add(spacer);
    }
    object.add(panel,antennas,enclosure,carrier,rear);
    function show({mated=true,inside=false,xray=false}={}) {
      antennas.visible = mated;
      // The strap ring stays under the nut when the cap comes off.
      cap.children.forEach((c,i) => c.visible = mated || i===2);
      enclosure.visible = !inside;
      enclosure.material = xray ? ghost : mat.case;
      enclosure.castShadow = !xray;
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
  function draw(){renderer.render(scene,camera)}
  let active = Object.keys(views)[0];
  const nav = document.querySelector('nav');
  function select(key) {
    active = key;
    for (const btn of nav.children) btn.setAttribute('aria-pressed',String(btn.textContent===key));
    views[key]();
  }
  for (const key of Object.keys(views)) {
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
  still.src = '../../images/tracker/' + (['boards','plate'].includes(model) ? model : 'radio') + '.jpg';
  still.alt = canvas.getAttribute('aria-label').split('.')[0].replace('Interactive','Static');
  still.style.cssText = 'height:100%;width:100%;object-fit:contain;min-height:0';
  canvas.replaceWith(still);
  document.querySelector('#reset').remove();
  message.textContent = 'Showing a still image. The interactive view requires WebGL.';
  message.style.cssText = 'top:auto;font-size:12px;background:#fffd;padding:.4em';
  console.error(e);
});
