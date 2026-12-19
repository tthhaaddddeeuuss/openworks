// Tracker harness in mm. Panel outside at Z=0, board upwards (+Y).
// Control points are the proposed cable dress, not wire cutting lengths.
import * as THREE from 'three';
const v = (x,y,z) => new THREE.Vector3(x,y,z);
const curve = points => new THREE.CatmullRomCurve3(points.map(p => v(...p)));
export const ports = {
  LoRa:[-9.17,6.895,-87.19], GNSS:[-6.488,5.885,-101.31],
  BLE:[8.84,6.885,-75.53], USB:[-3.32,4.68,-58.62]
};
export const colours = {LoRa:'#067abc',GNSS:'#a13ba6',USB:'#c26a00',BLE:'#626371'};

// The 100 mm CAZN assembly is modelled with ~78 mm free between stiffeners.
// Keep two round returns, with the bottom run above the sled. Increase the
// length of the return leg as the plug withdraws. Width stays across X.
function flex(pull) {
  const [x,y,z] = ports.USB, radius=y/4, end=z+10.8+pull;
  const p = [[0,0,-14.9]], back = -38.85 + .26*pull, front = -20.15 + .76*pull;
  const turn = (centre,sign) => {
    const cy = sign < 0 ? radius : 3*radius;
    for (let i=0;i<=12;i++) {
      const t = Math.PI*i/12;
      p.push([0,cy-radius*Math.cos(t),centre+sign*radius*Math.sin(t)]);
    }
  };
  p.push([0,0,back+3],[0,0,back+1]);
  turn(back,-1);
  p.push([0,2*radius,back+1],[0,2*radius,front-1]);
  turn(front,1);
  for (let i=1;i<=16;i++) {
    const f=i/16, t=THREE.MathUtils.smoothstep(f,.08,.92);
    p.push([x*t,y,front+(end-front)*f]);
  }
  return curve(p);
}

export function paths({lift=0,pull=0,cell=0,battery=0,gap=0,rear=0,smaX=26.5}={}) {
  const paths = {
    LoRa:curve([[-24,0,-25],[-24,0,-33],[-19,2,-44],[-16.3,3,-54],
      [-19.2,3,-64],[-27,3.8,-73],[-29,5,-86],[-25,6.2,-96],[-18,7+lift*.5,-96],
      [-14,7.8+lift,-89],[-11.8,7.85+lift,-87.19],[-9.17,7.85+lift,-87.19]]),
    GNSS:curve([[smaX,0,-10.5],[smaX,0,-19],[21,1,-29],[12,2,-40],[13,3,-51],
      [24,3,-61],[29,3.7,-74],[29,4,-94],[26,5,-106],[19,6,-112],
      [10,7.6,-111],[3,8.35+lift*.38,-103],[0,8.35+lift*.7,-101.31],
      [-4.3,6.94+lift,-101.31],[-6.488,6.94+lift,-101.31]]),
    BLE:curve([[8.84,7.84+lift,-75.53],[12,7.84+lift,-75.53],[16,8.6+lift,-79],
      [17,9.5+lift*.45,-90],[13,10.15,-106],[12,9.8,-115-rear*.5],[12,6,-122-rear],[12,5.6,-125-rear]]),
    USB:flex(pull)
  };
  for (const d of [-1,1]) {
    const x=-9.5+d*.72, u=-11.75+d;
    const colour=d===1?'red':'black', end=-114+d*.85;
    paths[colour]=curve([[x,-6.94-cell,-60.4],[x,-6.94-cell,-57],
      [x,-4-cell*.4,-55.4],[x,1,-55.4],[x,4.6,-53.5+d],
      [-15,6.2+d*.62,-52+d],[-25,7+d*.72,-59],[-30.5,7.8+d*.72,-73],
      [-30.5,8.35+d*.72,-88],[-30,8.1+d*.72,-98],[-31.4,6+d*.72,-105],
      [-32.2+d*.68,4.35+d*.65,-111],[-32.5+d*.73,4.35,end],[-29-2.5*gap,4.35,end]]);
    paths[colour+'Ext']=curve([[-17+2.5*gap,4.35,end],[-12.5+d*.5,6.7+d*.73,end],
      [-9+d*.8,7.6+d*.72,-109],[-12+d,8.5,-101],[-16+d,9.25,-90],[-16+d,9.4,-78],
      [u,10.35+6*battery,-71],[u,10.35+6*battery,-68.5],[u,9.5+6*battery,-67.9]]);

  }
  return paths;
}

// A finite-width strip with a rectangular section. Duplicate edge vertices
// for crisp highlights at the corners, smooth shading along the length.
export function strip(path,width,thickness) {
  const verts=[], idx=[], n=256;
  const edges=[[-1,-1],[1,-1],[1,1],[-1,1]];
  for(let i=0;i<=n;i++) {
    const p=path.getPointAt(i/n), t=path.getTangentAt(i/n);
    const w=v(1,0,0).addScaledVector(t,-t.x).normalize();
    const h=t.clone().cross(w);
    for(let j=0;j<4;j++) {
      const a=verts.length/3;
      for(const [u,b] of [edges[j],edges[(j+1)%4]]) {
        verts.push(...p.clone().addScaledVector(w,u*width/2).addScaledVector(h,b*thickness/2).toArray());
      }
      if(i<n) idx.push(a,a+1,a+8,a+1,a+9,a+8);
    }
  }
  const geo=new THREE.BufferGeometry();
  geo.setAttribute('position',new THREE.Float32BufferAttribute(verts,3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return geo;
}
