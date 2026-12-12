// Shared by the STL viewer and the LoRa end-plate mock-up, so both show the printed parts
// from the same files, in the same colour and light.
import * as THREE from 'three';

// Binary STL: 80-byte header, uint32 triangle count, 50 bytes per triangle.
export function parseSTL(buf){
  const dv=new DataView(buf),n=dv.getUint32(80,true);
  if(84+50*n!==buf.byteLength)throw new Error('not a binary STL');
  const pos=new Float32Array(n*9);
  for(let i=0;i<n;i++){const o=84+50*i+12;for(let j=0;j<9;j++)pos[i*9+j]=dv.getFloat32(o+4*j,true);}
  const g=new THREE.BufferGeometry();
  g.setAttribute('position',new THREE.BufferAttribute(pos,3));
  g.computeVertexNormals();
  return g;
}

// Fetch and parse a binary STL.
export async function fetchSTL(url){
  const r=await fetch(url);
  if(!r.ok)throw new Error(url+': '+r.status);
  return parseSTL(await r.arrayBuffer());
}

// One of the published print files (assets/files/lora/), by name.
export function loadSTL(name){
  if(!/^[\w.-]+\.stl$/.test(name))return Promise.reject(new Error('bad file name'));
  return fetchSTL(new URL('../../files/lora/'+name,import.meta.url));
}

// One of Hammond's 1455J parts (assets/mockups/models/), converted from Hammond's STEP models.
// Box coordinates, mm: x across (78), y up (27, the slide-in bottom panel at -y), z along the box.
// The extrusion runs z -60..60; the bezel and end panel have z = 0 at the extrusion end, +z out of the box.
export function loadHammond(part){
  return fetchSTL(new URL('../models/hammond1455J_'+part+'.stl',import.meta.url));
}

// The printed parts' matt finish, also used for the box so the views look alike.
export const MATT={roughness:.58,metalness:.05};

// Printed parts: dark grey, matt.
export function printMaterial(){
  return new THREE.MeshStandardMaterial({color:0x3a3a3e,...MATT});
}

// Light from above, a key from the front left and a rim from behind; the scene's Y is up.
export function addLights(scene){
  scene.add(new THREE.HemisphereLight(0xffffff,0x8a8a8a,1.6));
  const key=new THREE.DirectionalLight(0xffffff,2.2);key.position.set(-60,120,90);scene.add(key);
  const rim=new THREE.DirectionalLight(0xffffff,0.8);rim.position.set(80,40,-60);scene.add(rim);
}
