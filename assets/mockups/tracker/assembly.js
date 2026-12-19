import * as THREE from 'three';
import {colours} from './routes.js';

// Points on the parts, expressed in Tracker's panel frame. The leaders
// follow the model when it is rotated, zoomed or pulled apart.
const steps=[
  'Fit the modules','Mount the board','Seat the cell','Fit the sockets',
  'Route the leads','Slide in the sled','Close the top','Close the base'
];
function notes(step,f,focus) {
  switch(step) {
    case 1:return [
      ['RAK4631 · 4×',0,7+14*f,-81],['RAK12501 · 1×',4,7+14*f,-99],
      ['USB-C',-3,5,-59],['Slot A',13.2,3.8,-98.65]
    ];
    case 2:return [
      ['M2.5 nuts · 4×',11,5+38*f,-115],['RAK19007',11,3+24*f,-65],
      ['3 mm spacers · 4×',-13,.56+10*f,-117],['M2.5 × 8 · 4×',-11,-3-23*f,-63]
    ];
    case 3:return [
      ['Flat LiPo',0,-11-19*f,-93],['Lead slot',-9,-3,-55],
      ['Cradle',20,-6,-93],['Finger notch',-22,-1,-34]
    ];
    case 4:return [
      ['Washer + nut',-24,0,3.8+22*f],['Cap',0,0,13+34*f],['Washer + nut',26.5,0,2+22*f],
      ['N · LoRa',-24,0,-23-26*f],['CAZN',0,0,-9-26*f],['SMA · GNSS',26.5,0,-9-26*f]
    ];
    case 5:
      if(focus==='USB')return [
        ['6 mm ribbon',0,4.68,-24],['USB-C plug',-3.32,5,-54+8*f],
        ['CAZN tail',0,0,-14.9],['RAK19007',-3.32,4.68,-59]
      ];
      if(focus==='LoRa')return [
        ['RAK4631',0,7,-82],['N bulkhead',-24,0,-21],
        ['LoRa U.FL',-9.17,7.85+7*f,-87.19,'LoRa'],['LoRa coax',-16.3,3,-54,'LoRa']
      ];
      if(focus==='GNSS')return [
        ['GNSS coax',29,4,-94,'GNSS'],['SMA bulkhead',26.5,0,-10.5,'GNSS'],
        ['J8',-6.49,6.94+7*f,-101.31,'GNSS'],['Receiver',4,7,-97]
      ];
      return [
        ['J8 · GNSS',-6.49,6.94+7*f,-101.31,'GNSS'],['SMA',26.5,0,-10.5,'GNSS'],
        ['LoRa U.FL',-9.17,7.85+7*f,-87.19,'LoRa'],['USB-C',-3.32,5,-53+8*f,'USB'],['N',-24,0,-25,'LoRa']
      ];
    case 6:return [
      ['Second slot',35,-2,-4.4-99*f],['Sled',25,-1,-50],
      ['Battery link',-23,4.35,-114],['Top bezel',-24,0,-4]
    ];
    case 7:return [
      ['TD.95',-24,0,42+30*f],['TS.16.0111',26.5,0,53+33*f],
      ['#6 screws · 4×',-35,-9.51,23*f],['Bezel',34,0,-4]
    ];
    case 8:return [
      ['Blank plate',30,-1,-128.8-36*f],['BLE antenna',10,6,-125.5-36*f],
      ['#6 screws · 4×',-35,-9.51,-128.8-68*f],['Battery link',-23,4.35,-114]
    ];
  }
}
function frame(step,focus,pose,portrait) {
  const horizontal=[1,0,0], top=[0,1,0], axial=[0,0,1];
  switch(step){
    case 1:return pose([1,.76,-.28],[-1,0,0],0,[0,14,-89],67,90);
    case 2:return pose([-1,.48,.21],horizontal,0,[0,6,-77],120,152);
    case 3:return pose([.75,-1,.38],[-1,0,0],0,[0,-9,-76],103,144);
    case 4:return pose([.15,-1,.52],top,0,[0,0,-1],128,105);
    case 5:
      if(focus==='USB')return pose([1,.32,.15],top,0,[-1,2,-36],36,82);
      if(focus==='LoRa')return pose([-.25,1,-.28],horizontal,0,[-7,4,-57],101,148);
      if(focus==='GNSS')return pose([-.22,1,-.25],horizontal,0,[3,5,-59],106,154);
      return pose([-.32,1,-.24],horizontal,0,[0,2,-59],104,portrait?163:152);
    case 6:return pose([-.42,1,-.35],horizontal,portrait?-32:-9,[0,0,-105],portrait?246:166,portrait?272:281);
    case 7:return pose([.44,-1,.53],axial,-12,[0,0,28],158,155);
    case 8:return pose([-.22,1,.51],horizontal,0,[0,0,-139],125,155);
  }
}

export function assembly({object,camera,canvas,place,pose,draw}) {
  const $=id=>document.getElementById(id);
  $('bench').appendChild($('reset'));
  const query=new URLSearchParams(location.search);
  let step=steps[Number(query.get('step'))-1]?Number(query.get('step')):1;
  let focus='All', f=1, animation;
  const svg=$('labels'), explode=$('explode');
  document.body.classList.add('assembly');
  $('bench').hidden=$('steps').hidden=false;
  const make=(tag,attrs)=>{
    const el=document.createElementNS(svg.namespaceURI,tag);
    for(const [k,val] of Object.entries(attrs))el.setAttribute(k,val);
    svg.appendChild(el);
    return el;
  };
  let marks=[];
  function prepare(){
    svg.replaceChildren();
    marks=notes(step,f,focus).map(([_t,_x,_y,_z,key])=>{
      const color=colours[key]||'#27262b';
      const line=make('path',{fill:'none',stroke:'#fff','stroke-width':3.5,opacity:.8});
      const ink=make('path',{fill:'none',stroke:color,'stroke-width':1.25});
      const dot=make('circle',{fill:color,r:3.4,stroke:'white','stroke-width':1.4});
      const text=make('text',{fill:color,'text-anchor':'middle'});
      return {line,ink,dot,text};
    });
  }
  function labels(){
    const w=canvas.clientWidth,h=canvas.clientHeight;
    const points=notes(step,f,focus);
    const n=points.length, split=Math.floor(n/2);
    points.forEach(([title,x,y,z],i)=>{
      const {line,ink,dot,text}=marks[i];
      const p=object.localToWorld(new THREE.Vector3(x,y,z)).project(camera);
      const px=(p.x+1)*w/2,py=(1-p.y)*h/2;
      const col=i<split?i:i-split, count=i<split?split:n-split;
      const margin=w<480 ? .2 : .16;
      const tx=(margin+col*(1-2*margin)/(count-1))*w;
      const ty=i<split?21:h-14;
      const stem=i<split?ty+6:ty-17;
      text.setAttribute('x',tx);
      text.setAttribute('y',ty);
      text.textContent=title;
      dot.setAttribute('cx',px);
      dot.setAttribute('cy',py);
      const d='M'+tx+' '+stem+' L'+tx+' '+(stem+(i<split?10:-10))+' L'+px+' '+py;
      line.setAttribute('d',d);
      ink.setAttribute('d',d);
      const outside=Math.abs(p.x)>1||Math.abs(p.y)>1;
      for(const el of [line,ink,dot,text])el.style.display=outside?'none':'';
    });
  }
  function btn(parent,title,caption,click){
    const b=document.createElement('button');
    b.type='button';
    b.textContent=caption;
    b.setAttribute('aria-label',title);
    b.title=title;
    b.onclick=click;
    $(parent).appendChild(b);
    return b;
  }
  const prev=btn('steps','Previous step','←',()=>go(step-1));
  const buttons=steps.map((name,i)=>btn('steps',(i+1)+' · '+name,i+1,()=>go(i+1)));
  const next=btn('steps','Next step','→',()=>go(step+1));
  const filters=['All','LoRa','GNSS','USB'].map(k=>{
    const title=k==='USB'?'USB-C':k;
    const b=btn('filters',title,title,()=>{focus=k;reset()});
    if(k!=='All'){
      const dot=document.createElement('i');
      dot.style.background=colours[k];
      b.prepend(dot);
    }
    return {k,b};
  });
  function go(number) {
    step=number;
    focus='All';
    reset();
  }
  function reset(){
    cancelAnimationFrame(animation);
    $('number').textContent=step;
    $('title').textContent=steps[step-1];
    canvas.setAttribute('aria-label','Step '+step+'. '+steps[step-1]+'. Drag to turn and pinch or scroll to zoom.');
    buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(step===i+1)));
    prev.disabled=step===1;
    next.disabled=step===8;
    $('filters').hidden=step!==5;
    filters.forEach(({k,b})=>b.setAttribute('aria-pressed',String(focus===k)));
    f=Number(explode.checked);
    place(step,f,focus);
    prepare();
    frame(step,focus,pose,canvas.clientWidth<480);
  }
  explode.onchange=()=>{
    cancelAnimationFrame(animation);
    const end=Number(explode.checked), start=f, time=performance.now();
    const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
    function tick(now){
      const t=reduce?1:THREE.MathUtils.smoothstep(now-time,0,580);
      f=start+(end-start)*t;
      place(step,f,focus);
      draw();
      if(t<1)animation=requestAnimationFrame(tick);
    }
    animation=requestAnimationFrame(tick);
  };
  return {reset,labels};
}
