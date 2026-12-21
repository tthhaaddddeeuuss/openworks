"""Read the actual print meshes and check the nominal fit. Run with NumPy."""
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parents[1]


def read(path):
    path = HERE / path
    data = np.fromfile(path, dtype='3<f4,(3,3)<f4,<u2', offset=84)
    count = np.fromfile(path, dtype='<u4', offset=80, count=1)[0]
    assert len(data) == count and path.stat().st_size == 84 + 50 * int(count)
    return data['f1'].astype(float)


def vertices(path):
    return np.unique(read(path).reshape(-1, 3), axis=0)


def near(actual, expected, tol=1e-5):
    np.testing.assert_allclose(actual, expected, atol=tol, rtol=0)


def solid(t):
    # Every edge must occur twice in opposite senses on one connected skin.
    points, indices = np.unique(t.reshape(-1, 3), axis=0, return_inverse=True)
    links = defaultdict(set)
    for a, b, c in indices.reshape(-1, 3):
        for u, v in ((a,b), (b,c), (c,a)):
            assert v not in links[u]
            links[u].add(v)
    assert all(u in links[v] for u in links for v in links[u])
    assert len(points) - len(t) / 2 == 2
    seen, todo = set(), {0}
    while todo:
        i = todo.pop()
        seen.add(i)
        todo.update(links[i] - seen)
    assert len(seen) == len(points)
    a, b, c = t.transpose(1, 0, 2)
    normals = np.cross(b-a, c-a)
    assert np.min(np.linalg.norm(normals, axis=1)) > 1e-8
    volume = (normals * a).sum() / 6
    assert volume > 0
    print(f'One closed solid, {len(t)} facets, {volume:.2f} mm³')
    return points


def thread(t):
    # Intersect the actual bore edges with 96 radial half-planes between
    # mesh columns. A mirrored thread or a stack of rings fails this check.
    profile = t[(np.hypot(*t[:,:,:2].T).max(axis=0) < 8.3) & (t[:,:,2].min(axis=1) > 4)]
    edges = np.concatenate([profile[:,[i-1,i]] for i in range(3)])
    pitch = 25.4 / 27
    worst = 0.0
    for turns in (np.arange(96) + .21) / 96:
        phi = turns * 2 * np.pi
        s = edges[:,:,1]*np.cos(phi) - edges[:,:,0]*np.sin(phi)
        hit = (s[:,0] < 0) != (s[:,1] < 0)
        a, b = edges[hit].transpose(1,0,2)
        q = a + (b-a) * (s[hit,0] / (s[hit,0]-s[hit,1]))[:,None]
        r = q[:,0]*np.cos(phi) + q[:,1]*np.sin(phi)
        # STL is coin face down. Recover depth from the open end and reverse
        # the azimuth as well. Test the UN flank about its pitch cylinder.
        z = 9 - q[:,2]
        order = np.argsort(z[r>0])
        z, r = z[r>0][order], r[r>0][order]
        near(z[[0,-1]], [0,4.9])
        span = np.linspace(.45, 4.45, 801)
        phase = np.abs((span / pitch + turns + .5) % 1 - .5)
        basic = 15.875/2 - .3247595264*pitch
        ref = basic + .0625 + np.sqrt(3)*pitch*np.clip(.25-phase, -.125, .1875)
        error = np.max(np.abs(np.interp(span, z, r)-ref))
        worst = max(worst, error)
    assert worst < .004, worst
    print(f'RH, {pitch:.6f} mm lead, max sampled radial error {worst:.4f} mm')


def fit(v, triangles):
    near(np.ptp(v, axis=0), [19,19,9])
    near(v[:,2].min(), 0)
    bottom = triangles[np.isclose(triangles[:,:,2], 1.6).all(axis=1)].reshape(-1, 3)
    slot = np.ptp(bottom[:,1])
    near([slot, np.ptp(bottom[:,0])], [2.6,19])
    near(np.min(np.abs(v[v[:,2] < 1.599,1])), slot/2)
    seat = v[np.isclose(v[:,2], 3.1)]
    near(np.ptp(seat, axis=0), [16,16,0])
    web = seat[0,2] - bottom[0,2]
    near(web, 1.5)

    plate = vertices('files/hammond1455J_endplate_bottom_CAZN-hex.stl')
    corners = plate[np.isclose(plate[:,2], .6)]
    assert len(corners) == 6
    c = corners[np.argsort(np.arctan2(corners[:,1], corners[:,0])), :2]
    well = np.linalg.norm((c + np.roll(c,1,axis=0))/2, axis=1).min()
    depths = [plate[np.linalg.norm(plate[:,:2]-p,axis=1)<1e-5,2].max() for p in c]
    near(depths, 14.4)
    nut = vertices('models/cazn_nut.stl')
    seal = vertices('models/cazn_seal.stl')
    # The seated height follows from the uncompressed washer in box
    # coordinates, measured from the nut base on the well floor.
    floor = nut[:,2].min()
    face = seal[:,2].max() - floor + seat[0,2]
    recess = min(depths) - face
    gap = face - np.ptp(v[:,2]) - np.ptp(nut[:,2])
    clearance = well - np.hypot(v[:,0], v[:,1]).max()
    near([clearance, recess, gap], [.8, .5, 1.4])
    coin = vertices('models/coin_ring.stl')
    radius, thickness = np.ptp(coin[:,0])/2, np.ptp(coin[:,2])
    # At full insertion the largest coin chord inside the well is at the lip.
    half_chord = np.sqrt(radius**2 - (radius-recess-bottom[0,2])**2)
    near(slot - thickness, .27)
    assert np.hypot(half_chord, thickness/2) < well
    print(f'Web {web:.2f}, side {clearance:.2f}, recess {recess:.2f}, nut gap {gap:.2f} mm')
    print(f'1 euro coin clears the well, {slot-thickness:.2f} mm total slot clearance')


if __name__ == '__main__':
    triangles = read('files/CAZN_slotted_cap_5-8-27_UNS.stl')
    fit(solid(triangles), triangles)
    thread(triangles)
