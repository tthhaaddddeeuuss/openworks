"""Small STL writer for these separated, convex profile loops. Millimetres."""
import math
from collections import Counter

def arc(x,y,r,first,last,n):
    for i in range(n+1):
        a=math.radians(first+(last-first)*i/n)
        yield round(x+r*math.cos(a),8),round(y+r*math.sin(a),8)

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])

def edges(loop):
    return zip(loop,loop[1:]+loop[:1])

def circumcircle(a,b,c):
    x,y=b[0]-a[0],b[1]-a[1]
    u,v=c[0]-a[0],c[1]-a[1]
    s,t=x*x+y*y,u*u+v*v
    d=2*(x*v-y*u)
    i,j=(s*v-t*y)/d,(t*x-s*u)/d
    return (a[0]+i,a[1]+j,i*i+j*j)

def cap(loops,z):
    # Bowyer-Watson. Reject unsupported arrangements if any boundary edge is lost.
    outer=((-10000,-5000),(10000,-5000),(0,10000))
    tris={outer:circumcircle(*outer)}
    for loop in loops:
        for p in loop:
            cavity=[tri for tri,(x,y,r2) in tris.items()
                    if (p[0]-x)**2+(p[1]-y)**2 < r2-1e-10]
            border=set()
            for tri in cavity:
                del tris[tri]
                for a,b in edges(tri):
                    if (b,a) in border:
                        border.remove((b,a))
                    else:
                        border.add((a,b))
            for a,b in sorted(border):
                assert cross(a,b,p)>0
                tris[a,b,p]=circumcircle(a,b,p)
    used=Counter()
    for tri in tris:
        if any(v in outer for v in tri):
            continue
        mid=tuple(sum(row)/3 for row in zip(*tri))
        if any(all(cross(a,b,mid)>=0 for a,b in edges(loop)) for loop in loops[1:]):
            continue
        used.update(edges(tri))
        yield tuple((x,y,z) for x,y in tri)
    for i,loop in enumerate(loops):
        for a,b in edges(loop):
            assert used[a,b]==(i==0) and used[b,a]==(i!=0), (a,b,used[a,b],used[b,a])

def save_mesh(part,corners,sink,path):
    def rounded(rect):
        pts=[v for x,y,a in corners(rect) for v in arc(x,y,rect[4],a,a+90,8)]
        if rect!=part.window:
            return pts
        result=[]
        for a,b in edges(pts):
            count=math.ceil(math.dist(a,b)/5)
            for i in range(count):
                result.append(tuple(c+(d-c)*i/count for c,d in zip(a,b)))
        return result
    def loops(back):
        result=[rounded(part.outline())]
        if part.window:
            result.append(rounded(part.window))
        for x,y,d in part.cuts():
            r=(sink if back and part.sink else d)/2
            result.append(list(arc(x,y,r,0,360,32))[:-1])
        return result
    bottom,top=loops(True),loops(False)
    faces=[tri[::-1] for tri in cap(bottom,0.)]+list(cap(top,part.t))
    for k,(lo,hi) in enumerate(zip(bottom,top)):
        levels=[(0.,lo)]
        if lo!=hi:
            levels.append(((sink-part.cuts()[k-1][2])/2,hi))
        levels.append((part.t,hi))
        for (z0,lower),(z1,upper) in zip(levels,levels[1:]):
            for (a,b),(c,d) in zip(edges(lower),edges(upper)):
                a,b,c,d=(*a,z0),(*b,z0),(*c,z1),(*d,z1)
                for tri in ((a,b,d),(a,d,c)):
                    faces.append(tri[::-1] if k else tri)

    def fmt(v):
        return ' '.join(f'{x:.8g}' for x in v)
    with path.open('w') as f:
        print('solid',part.name,file=f)
        for tri in faces:
            n=[cross(*(p[i:]+p[:i] for p in tri)) for i in (1,2,0)]
            length=math.hypot(*n)
            print('facet normal',fmt(a/length for a in n),file=f)
            print(' outer loop',file=f)
            for pt in tri:
                print('  vertex',fmt(pt),file=f)
            print(' endloop',file=f)
            print('endfacet',file=f)
        print('endsolid',part.name,file=f)
