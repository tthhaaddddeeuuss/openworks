// Check the installed reference scene against the same budgets as verify.py.
// Component stand-ins and sample cable routes do not establish physical fit.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {assembly,T} from './scene.mjs';
const read=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
const d=JSON.parse(read('models/dims.json'));
const s=assembly(d,read('files/sled.stl'));
const bounds=g=>new T.Box3().setFromObject(s.getObjectByName(g));
const all=new T.Box3().setFromObject(s);
for(const [axis,target] of [['x',98.9],['y',218]]){
  assert(Math.abs(bounds('Sled').max[axis]-target)<1e-4);
  assert(Math.abs(bounds('Sled').min[axis])<1e-4)
}
assert(all.min.z>=-2.5 && all.max.z<=1.6+25+12);
assert(bounds('UPS').max.z-d.sheet-d.upsPost<=12);
assert(bounds('Cells').min.z>=d.sheet+1);
assert(bounds('Cells').min.x>=25 && bounds('Cells').max.x<=69);
assert(bounds('Pi').min.y-bounds('UPS').max.y>=12);
assert(bounds('GW16167').max.z-d.sheet-d.piPost<28.5);
for(const g of ['Pi','UPS','GW16167','WM1302','Leads','Cells','Fasteners']){
  const b=bounds(g);
  assert(b.min.x>=6 && b.max.x<=93);
  assert(b.min.y>=0 && b.max.y<=219); // coax ends at the panel
  const fmt=p=>p.toArray().map(n=>n.toFixed(2)).join(', ');
  console.log(g,fmt(b.min),'to',fmt(b.max));
}
console.log('Reference geometry within design envelopes.');
