"""Re-read files from disk, independent of generator. Run without -O."""
from collections import Counter, defaultdict
from pathlib import Path
from math import dist, pi, isclose
import sys
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'files'
if not __debug__:
    sys.exit('Run without -O')

def grid(xs,ys,d=2.9):
    return [(x,y,d) for x in xs for y in ys]

# Local coordinates derived separately from board edge datums.
pi_mount=grid([22.5,71.5],[115.5,173.5])
ups_mount=grid([22.5,71.5],[17.5,75.5,37.5,95.5])
ties=grid([80,89],[105,169],3.2)+grid([7,14],[136,190],3.2)
sizes={'sled':(98.9,218,1.6,pi_mount+ups_mount+ties),
       'gauge':(98.9,20,1.6,grid([22.5,71.5],[10]))}

def dxf(name,w,h,holes):
    data=(OUT/(name+'.dxf')).read_text().splitlines()
    assert len(data)%2==0 and data[-1]=='EOF'
    records=[]
    for code,value in zip(data[::2],data[1::2]):
        if int(code)==0:
            records.append({0:value})
        else:
            records[-1][int(code)]=value
    circles=[]
    profiles={}
    for s in records:
        if s[0]=='CIRCLE':
            circles.append((float(s[10]),float(s[20]),2*float(s[40])))
        if s[0]=='POLYLINE':
            assert s[70]=='1'
            profiles[s[8]]=[]
        if s[0]=='VERTEX':
            profiles[s[8]].append(tuple(float(s[i]) for i in (10,20,42)))
    assert sorted(circles)==sorted(holes)
    expected={'PROFILE':(0,0,w,h,1.5)}
    assert profiles.keys()==expected.keys()
    for key,(a,b,c,d,r) in expected.items():
        vertices=profiles[key]
        pts=[(c-r,b),(c,b+r),(c,d-r),(c-r,d),(a+r,d),(a,d-r),(a,b+r),(a+r,b)]
        assert len(vertices)==8
        for i,(x,y,bulge) in enumerate(vertices):
            assert (x,y)==pts[i] and abs(bulge-(0 if i%2 else 2**.5-1))<1e-10
    return circles

def inspect(name,w,h,t,holes):
    raw=(OUT/(name+'.stl')).read_text().splitlines()
    assert raw[0]=='solid '+name and raw[-1]=='endsolid '+name
    n=(len(raw)-2)//7
    assert len(raw)==2+7*n
    edges=Counter()
    adj=defaultdict(set)
    vol=0.
    for i in range(1,len(raw)-1,7):
        assert raw[i].startswith('facet normal ') and raw[i+1].strip()=='outer loop'
        assert raw[i+5].strip()=='endloop' and raw[i+6].strip()=='endfacet'
        assert all(row.strip().startswith('vertex ') for row in raw[i+2:i+5])
        face=tuple(float(v) for row in [raw[i]]+raw[i+2:i+5] for v in row.split()[-3:])
        a,b,c=face[3:6],face[6:9],face[9:12]
        for u,v in ((a,b),(b,c),(c,a)):
            assert dist(u,v)>1e-6
            edges[u,v]+=1
            adj[u].add(v)
        cross=lambda u,v: [u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
        dot=lambda u,v: sum(x*y for x,y in zip(u,v))
        sub=lambda u,v: [x-y for x,y in zip(u,v)]
        assert dot(cross(sub(b,a),sub(c,a)),face[:3])>1e-8
        vol+=dot(a,cross(b,c))/6
    assert all(cnt==1 and edges[b,a]==1 for (a,b),cnt in edges.items())
    todo=[a]; seen=set()
    while todo:
        v=todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adj[v]-seen)
    assert seen==set(adj)
    assert len(adj)-len(edges)//2+n==2-2*len(holes)
    for axis,limit in zip(zip(*adj),(w,h,t)):
        assert abs(min(axis))<1e-6 and abs(max(axis)-limit)<1e-5
    ideal=(w*h-(4-pi)*1.5**2)*t
    for x,y,d in holes:
        r=d/2
        ideal-=pi*r*r*t
        levels=[(t,r),(0,r)]
        for z,radius in levels:
            ring=[dist(p[:2],(x,y)) for p in adj if abs(p[2]-z)<1e-5]
            assert sum(abs(e-radius)<2e-5 for e in ring)==32 and min(ring)>radius-2e-5
    assert isclose(vol,ideal,rel_tol=.001)
    print(f'{name:11}  {w} x {h} x {t}   {len(holes):2} bores   {n:4} facets   {vol:9.2f} / {ideal:9.2f} mm³')

def screen(cuts):
    import json
    d=json.loads((BASE/'models/dims.json').read_text())
    assert (d['width'],d['length'],d['sheet'])==sizes['sled'][:3]
    assert [d[k] for k in ('centre','upsY','piY','piPost','hatPost','upsPost')]==[47,14,112,5,11,25]
    assert sorted(cuts)==sorted([(x,y,2.9) for key in ('pi','ups','turned') for x,y in d[key]]
                                +[(x,y,3.2) for x,y in d['ties']])
    for key,y0 in [('pi',112),('ups',14),('turned',14)]:
        assert sorted((x-19,(y-y0 if key!='turned' else 85-y+y0)) for x,y in d[key])==[
            (3.5,3.5),(3.5,61.5),(52.5,3.5),(52.5,61.5)]
    for i,(x,y,r) in enumerate(cuts):
        assert min(x,98.9-x)-r/2>=5    # leave both capture strips unbroken
        for a,b,s in cuts[i+1:]:
            assert dist((x,y),(a,b))-(r+s)/2>=3.5
    print('Pi, standard UPS and reversed UPS patterns agree with the drawing datums.')
    print('\nConditional checks, all units mm. See README for the required envelopes.')
    def check(title,actual,limit):
        assert actual+1e-9>=limit,(title,actual,limit)
        print(f'{title:47} {actual:5.2f}   >= {limit:.2f}')
    # Extrusion envelope is constant along insertion. Worst float puts one edge
    # at a groove root. Only the 2.5 lip is credited on the opposite side.
    check('Groove roots minus sled, total',99.49-99,.30)
    check('Far lip engagement with full lateral float',2.5-(100.51-98.8),.75)
    check('Slot height minus stock, measured slot >= 1.9',1.9-1.7,.20)
    check('Body length minus sled, total',219.5-218.2,1.0)
    check('Right rib to 18 mm plug and strain relief',98.8-2.5-75-18-.5,2)
    check('Left rib to 13 mm plug and strain relief',19-.5-13-2.5,2)
    check('Rear screw heads and ties to wall',4.5-2.5,1.5)
    check('Pi assembly to front, including RF plug',49.14-(9+1.7+5.1+28.5),1)
    check('UPS to front, including free pogos and covers',49.14-(9+1.7+25.1+12),1)
    check('Cell pack to sled',24.9-23.8,1)
    check('Holder to posts each side (centred)',(49-4.5-44)/2,.20)
    check('Gap between boards after relative placement',112-99-1,10)
    check('Top after 18 mm from Pi edge, inc. overhang',217.8-197-18-.5,2)
    check('Bottom after 11 mm from UPS edge',14-11-.5,2)
    print('Reject 1455L2201BK, 30.50 exterior < 25 + 12 UPS stack alone.')
    print('Reject 1455K1601BK, 160 length < 170 of bare PCBs.')

if __name__=='__main__':
    print('Rev B   |   DXF and STL readback   |   mesh / analytic volume')
    files={}
    for name,(w,h,t,holes) in sizes.items():
        files[name]=dxf(name,w,h,holes)
        inspect(name,w,h,t,files[name])
    svg=ET.parse(OUT/'template.svg').getroot()
    assert [svg.get(k) for k in ('width','height','viewBox')]==['210mm','297mm','0 0 210 297']
    assert len(svg.findall('.//{*}circle'))==22
    screen(files['sled'])
    print('\nPASS for the manufacturing files and stated assumptions. Real fit and power are open.')
