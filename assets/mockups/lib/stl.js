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

// Fetch one of the published print files (assets/files/lora/) by name.
export async function loadSTL(name){
  if(!/^[\w.-]+\.stl$/.test(name))throw new Error('bad file name');
  const r=await fetch(new URL('../../files/lora/'+name,import.meta.url));
  if(!r.ok)throw new Error(name+': '+r.status);
  return parseSTL(await r.arrayBuffer());
}

// Printed parts: dark grey, matt.
export function printMaterial(){
  return new THREE.MeshStandardMaterial({color:0x3a3a3e,roughness:.58,metalness:.05});
}

// Light from above, a key from the front left and a rim from behind; the scene's Y is up.
export function addLights(scene){
  scene.add(new THREE.HemisphereLight(0xffffff,0x8a8a8a,1.6));
  const key=new THREE.DirectionalLight(0xffffff,2.2);key.position.set(-60,120,90);scene.add(key);
  const rim=new THREE.DirectionalLight(0xffffff,0.8);rim.position.set(80,40,-60);scene.add(rim);
}
