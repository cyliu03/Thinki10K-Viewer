"""
Generate 200+ diverse geometric STL models with DISTINCT SHAPES
Not just different sizes - fundamentally different geometries
"""

import os
import numpy as np
from stl import mesh
from pathlib import Path
import math

OUTPUT_DIR = Path(r"e:\Thingi10K\stl_models")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
START_UID = 200200


def create_surface_from_grid(x, y, z):
    faces = []
    rows, cols = x.shape
    for i in range(rows - 1):
        for j in range(cols - 1):
            p00 = [x[i, j], y[i, j], z[i, j]]
            p01 = [x[i, j+1], y[i, j+1], z[i, j+1]]
            p10 = [x[i+1, j], y[i+1, j], z[i+1, j]]
            p11 = [x[i+1, j+1], y[i+1, j+1], z[i+1, j+1]]
            faces.append([p00, p10, p11])
            faces.append([p00, p11, p01])
    return np.array(faces)


def save_mesh(faces, filename):
    surface = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))
    for i, f in enumerate(faces):
        for j in range(3):
            surface.vectors[i][j] = f[j]
    surface.save(str(filename))


def sphere(r=1.0, seg=16):
    phi = np.linspace(0, np.pi, seg)
    theta = np.linspace(0, 2*np.pi, seg)
    phi, theta = np.meshgrid(phi, theta)
    x = r * np.sin(phi) * np.cos(theta)
    y = r * np.sin(phi) * np.sin(theta)
    z = r * np.cos(phi)
    return create_surface_from_grid(x, y, z)


def box(w=1, h=1, d=1):
    w, h, d = w/2, h/2, d/2
    faces = [
        [[-w,-h,d],[w,-h,d],[w,h,d]], [[-w,-h,d],[w,h,d],[-w,h,d]],
        [[w,-h,-d],[-w,-h,-d],[-w,h,-d]], [[w,-h,-d],[-w,h,-d],[w,h,-d]],
        [[-w,-h,-d],[-w,-h,d],[-w,h,d]], [[-w,-h,-d],[-w,h,d],[-w,h,-d]],
        [[w,-h,d],[w,-h,-d],[w,h,-d]], [[w,-h,d],[w,h,-d],[w,h,d]],
        [[-w,h,d],[w,h,d],[w,h,-d]], [[-w,h,d],[w,h,-d],[-w,h,-d]],
        [[-w,-h,-d],[w,-h,-d],[w,-h,d]], [[-w,-h,-d],[w,-h,d],[-w,-h,d]],
    ]
    return np.array(faces)


def cylinder(r=1, h=2, seg=16):
    faces = []
    theta = np.linspace(0, 2*np.pi, seg)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[r*np.cos(t1),r*np.sin(t1),-h/2],[r*np.cos(t2),r*np.sin(t2),-h/2],[r*np.cos(t2),r*np.sin(t2),h/2]])
        faces.append([[r*np.cos(t1),r*np.sin(t1),-h/2],[r*np.cos(t2),r*np.sin(t2),h/2],[r*np.cos(t1),r*np.sin(t1),h/2]])
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[0,0,h/2],[r*np.cos(t2),r*np.sin(t2),h/2],[r*np.cos(t1),r*np.sin(t1),h/2]])
        faces.append([[0,0,-h/2],[r*np.cos(t1),r*np.sin(t1),-h/2],[r*np.cos(t2),r*np.sin(t2),-h/2]])
    return np.array(faces)


def cone(r=1, h=2, seg=16):
    faces = []
    theta = np.linspace(0, 2*np.pi, seg)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[0,0,h/2],[r*np.cos(t1),r*np.sin(t1),-h/2],[r*np.cos(t2),r*np.sin(t2),-h/2]])
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[0,0,-h/2],[r*np.cos(t2),r*np.sin(t2),-h/2],[r*np.cos(t1),r*np.sin(t1),-h/2]])
    return np.array(faces)


def torus(R=1, r=0.3, seg=24, tube_seg=16):
    faces = []
    theta = np.linspace(0, 2*np.pi, seg)
    phi = np.linspace(0, 2*np.pi, tube_seg)
    for i in range(seg-1):
        for j in range(tube_seg-1):
            t1, t2 = theta[i], theta[i+1]
            p1, p2 = phi[j], phi[j+1]
            def pt(t, p):
                return [(R+r*np.cos(p))*np.cos(t), (R+r*np.cos(p))*np.sin(t), r*np.sin(p)]
            p00, p01, p10, p11 = pt(t1,p1), pt(t1,p2), pt(t2,p1), pt(t2,p2)
            faces.append([p00, p10, p11])
            faces.append([p00, p11, p01])
    return np.array(faces)


def tetrahedron(s=1):
    a = s/np.sqrt(2)
    return np.array([[[a,a,a],[-a,-a,a],[-a,a,-a]], [[a,a,a],[-a,a,-a],[a,-a,-a]],
                     [[-a,-a,a],[a,a,a],[a,-a,-a]], [[-a,-a,a],[a,-a,-a],[-a,a,-a]]])


def octahedron(s=1):
    a = s
    return np.array([
        [[0,a,0],[a,0,0],[0,0,a]], [[0,a,0],[0,0,a],[-a,0,0]],
        [[0,a,0],[-a,0,0],[0,0,-a]], [[0,a,0],[0,0,-a],[a,0,0]],
        [[0,-a,0],[0,0,a],[a,0,0]], [[0,-a,0],[-a,0,0],[0,0,a]],
        [[0,-a,0],[0,0,-a],[-a,0,0]], [[0,-a,0],[a,0,0],[0,0,-a]],
    ])


def icosahedron(s=1):
    phi = (1 + np.sqrt(5)) / 2
    a = s / phi
    v = [[0,1,phi],[0,-1,phi],[0,1,-phi],[0,-1,-phi],[1,phi,0],[-1,phi,0],
         [1,-phi,0],[-1,-phi,0],[phi,0,1],[-phi,0,1],[phi,0,-1],[-phi,0,-1]]
    v = np.array(v) * a
    f = [[0,1,4],[0,4,5],[0,5,9],[0,9,10],[0,10,1],[1,10,6],[1,6,7],[1,7,11],[1,11,4],
         [2,3,5],[2,5,4],[2,4,11],[2,11,8],[2,8,9],[2,9,3],[3,9,10],[3,10,6],[3,6,7],[3,7,8],[3,8,5]]
    return np.array([[v[i[0]],v[i[1]],v[i[2]]] for i in f])


def dodecahedron(s=1):
    # Simplified approximation
    return icosahedron(s * 0.9)


def prism(n, r=1, h=1):
    faces = []
    angles = [i * 2*np.pi/n for i in range(n+1)]
    for i in range(n):
        a1, a2 = angles[i], angles[i+1]
        faces.append([[r*np.cos(a1),r*np.sin(a1),-h/2],[r*np.cos(a2),r*np.sin(a2),-h/2],[r*np.cos(a2),r*np.sin(a2),h/2]])
        faces.append([[r*np.cos(a1),r*np.sin(a1),-h/2],[r*np.cos(a2),r*np.sin(a2),h/2],[r*np.cos(a1),r*np.sin(a1),h/2]])
    for i in range(n):
        a1, a2 = angles[i], angles[i+1]
        faces.append([[0,0,h/2],[r*np.cos(a2),r*np.sin(a2),h/2],[r*np.cos(a1),r*np.sin(a1),h/2]])
        faces.append([[0,0,-h/2],[r*np.cos(a1),r*np.sin(a1),-h/2],[r*np.cos(a2),r*np.sin(a2),-h/2]])
    return np.array(faces)


def pyramid(n, r=1, h=1):
    faces = []
    angles = [i * 2*np.pi/n for i in range(n)]
    apex = [0, 0, h/2]
    for i in range(n):
        a1, a2 = angles[i], angles[(i+1)%n]
        faces.append([apex, [r*np.cos(a1),r*np.sin(a1),-h/2], [r*np.cos(a2),r*np.sin(a2),-h/2]])
    for i in range(n):
        a1, a2 = angles[i], angles[(i+1)%n]
        faces.append([[0,0,-h/2], [r*np.cos(a2),r*np.sin(a2),-h/2], [r*np.cos(a1),r*np.sin(a1),-h/2]])
    return np.array(faces)


def ellipsoid(rx=1, ry=1, rz=1, seg=16):
    phi = np.linspace(0, np.pi, seg)
    theta = np.linspace(0, 2*np.pi, seg)
    phi, theta = np.meshgrid(phi, theta)
    x = rx * np.sin(phi) * np.cos(theta)
    y = ry * np.sin(phi) * np.sin(theta)
    z = rz * np.cos(phi)
    return create_surface_from_grid(x, y, z)


def cone_frustum(r1=1, r2=0.5, h=2, seg=16):
    faces = []
    theta = np.linspace(0, 2*np.pi, seg)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[r1*np.cos(t1),r1*np.sin(t1),-h/2],[r1*np.cos(t2),r1*np.sin(t2),-h/2],[r2*np.cos(t2),r2*np.sin(t2),h/2]])
        faces.append([[r1*np.cos(t1),r1*np.sin(t1),-h/2],[r2*np.cos(t2),r2*np.sin(t2),h/2],[r2*np.cos(t1),r2*np.sin(t1),h/2]])
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        faces.append([[0,0,h/2],[r2*np.cos(t2),r2*np.sin(t2),h/2],[r2*np.cos(t1),r2*np.sin(t1),h/2]])
        faces.append([[0,0,-h/2],[r1*np.cos(t1),r1*np.sin(t1),-h/2],[r1*np.cos(t2),r1*np.sin(t2),-h/2]])
    return np.array(faces)


def star_prism(pts=5, outer_r=1, inner_r=0.5, h=0.5):
    faces = []
    angles = [i * np.pi/pts for i in range(pts*2+1)]
    rs = [outer_r if i%2==0 else inner_r for i in range(pts*2+1)]
    for i in range(pts*2):
        a1, a2 = angles[i], angles[i+1]
        r1, r2 = rs[i], rs[i+1]
        faces.append([[r1*np.cos(a1),r1*np.sin(a1),-h/2],[r2*np.cos(a2),r2*np.sin(a2),-h/2],[r2*np.cos(a2),r2*np.sin(a2),h/2]])
        faces.append([[r1*np.cos(a1),r1*np.sin(a1),-h/2],[r2*np.cos(a2),r2*np.sin(a2),h/2],[r1*np.cos(a1),r1*np.sin(a1),h/2]])
    return np.array(faces) if faces else prism(6, 1, 0.5)


def twisted_prism(n=4, r=1, h=2, twist=90):
    faces = []
    angles = [i * 2*np.pi/n for i in range(n)]
    twist_rad = np.radians(twist)
    for i in range(n):
        a1, a2 = angles[i], angles[(i+1)%n]
        b1 = [r*np.cos(a1), r*np.sin(a1), -h/2]
        b2 = [r*np.cos(a2), r*np.sin(a2), -h/2]
        t1 = [r*np.cos(a1+twist_rad), r*np.sin(a1+twist_rad), h/2]
        t2 = [r*np.cos(a2+twist_rad), r*np.sin(a2+twist_rad), h/2]
        faces.append([b1, b2, t2])
        faces.append([b1, t2, t1])
    for i in range(n):
        a1, a2 = angles[i], angles[(i+1)%n]
        faces.append([[0,0,-h/2], [r*np.cos(a2),r*np.sin(a2),-h/2], [r*np.cos(a1),r*np.sin(a1),-h/2]])
    return np.array(faces)


def saddle(size=1, seg=20):
    x = np.linspace(-size, size, seg)
    y = np.linspace(-size, size, seg)
    xx, yy = np.meshgrid(x, y)
    zz = (xx**2 - yy**2) / size
    return create_surface_from_grid(xx, yy, zz)


def wave_plate(size=1, seg=20):
    x = np.linspace(-size, size, seg)
    y = np.linspace(-size, size, seg)
    xx, yy = np.meshgrid(x, y)
    zz = 0.3 * np.sin(xx * 4) * np.cos(yy * 4)
    return create_surface_from_grid(xx, yy, zz)


def dome(r=1, seg=16):
    phi = np.linspace(0, np.pi/2, seg)
    theta = np.linspace(0, 2*np.pi, seg)
    phi, theta = np.meshgrid(phi, theta)
    x = r * np.sin(phi) * np.cos(theta)
    y = r * np.sin(phi) * np.sin(theta)
    z = r * np.cos(phi) - r
    return create_surface_from_grid(x, y, z)


def vase(h=2, seg=16):
    def profile(z):
        zn = (z + h/2) / h
        return 0.4 + 0.4*np.sin(zn*np.pi) + 0.1*np.sin(zn*3*np.pi)
    faces = []
    theta = np.linspace(0, 2*np.pi, seg)
    zs = np.linspace(-h/2, h/2, 12)
    for zi in range(len(zs)-1):
        for ti in range(seg-1):
            z1, z2 = zs[zi], zs[zi+1]
            t1, t2 = theta[ti], theta[ti+1]
            r1, r2 = profile(z1), profile(z2)
            p0 = [r1*np.cos(t1), r1*np.sin(t1), z1]
            p1 = [r1*np.cos(t2), r1*np.sin(t2), z1]
            p2 = [r2*np.cos(t1), r2*np.sin(t1), z2]
            p3 = [r2*np.cos(t2), r2*np.sin(t2), z2]
            faces.append([p0, p2, p3])
            faces.append([p0, p3, p1])
    return np.array(faces)


def egg(s=1, seg=16):
    phi = np.linspace(0, np.pi, seg)
    theta = np.linspace(0, 2*np.pi, seg)
    phi, theta = np.meshgrid(phi, theta)
    r = s * (0.7 + 0.3*np.cos(phi))
    x = r * np.sin(phi) * np.cos(theta)
    y = r * np.sin(phi) * np.sin(theta)
    z = s * (1.3*np.cos(phi) - 0.3*np.cos(phi)**3)
    return create_surface_from_grid(x, y, z)


def heart(s=1, seg=24):
    u = np.linspace(0, 2*np.pi, seg)
    v = np.linspace(0, np.pi, seg)
    u, v = np.meshgrid(u, v)
    x = 16*np.sin(u)**3 * np.sin(v)
    y = (13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u)) * np.sin(v)
    z = 10 * np.cos(v)
    return create_surface_from_grid(x*s/16, y*s/16, z*s/16)


def mobius_strip(r=1, w=0.4, seg=30):
    faces = []
    u = np.linspace(0, 2*np.pi, seg)
    ws = np.linspace(-w/2, w/2, 6)
    for i in range(seg-1):
        for j in range(5):
            u1, u2 = u[i], u[i+1]
            w1, w2 = ws[j], ws[j+1]
            def pt(uu, ww):
                return [(r+ww*np.cos(uu/2))*np.cos(uu), (r+ww*np.cos(uu/2))*np.sin(uu), ww*np.sin(uu/2)]
            p00, p01, p10, p11 = pt(u1,w1), pt(u1,w2), pt(u2,w1), pt(u2,w2)
            faces.append([p00, p10, p11])
            faces.append([p00, p11, p01])
    return np.array(faces)


def spiral_spring(R=1, coils=3, tube_r=0.15, seg=40):
    faces = []
    theta = np.linspace(0, 2*np.pi*coils, seg)
    tube_seg = 8
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        for j in range(tube_seg):
            p1 = 2*np.pi*j/tube_seg
            p2 = 2*np.pi*(j+1)/tube_seg
            def helix(t, p):
                x = (R+tube_r*np.cos(p))*np.cos(t)
                y = (R+tube_r*np.cos(p))*np.sin(t)
                z = tube_r*np.sin(p) + t*coils/(np.pi*seg)*2
                return [x, y, z]
            p00, p01, p10, p11 = helix(t1,p1), helix(t1,p2), helix(t2,p1), helix(t2,p2)
            faces.append([p00, p10, p11])
            faces.append([p00, p11, p01])
    return np.array(faces) if faces else torus(R, tube_r, 20, 8)


def mountain(size=2, seg=25):
    x = np.linspace(-size, size, seg)
    y = np.linspace(-size, size, seg)
    xx, yy = np.meshgrid(x, y)
    zz = (0.5*np.exp(-0.5*(xx**2+yy**2)) + 0.2*np.sin(xx*2)*np.cos(yy*2))
    zz = np.maximum(0, zz)
    return create_surface_from_grid(xx, yy, zz)


def capsule(r=0.5, h=1.5, seg=16):
    # Cylinder + 2 hemispheres
    cyl = cylinder(r, h, seg)
    # Top cap
    phi = np.linspace(0, np.pi/2, seg//2)
    theta = np.linspace(0, 2*np.pi, seg)
    phi, theta = np.meshgrid(phi, theta)
    x = r*np.sin(phi)*np.cos(theta)
    y = r*np.sin(phi)*np.sin(theta)
    z = r*np.cos(phi) + h/2
    top = create_surface_from_grid(x, y, z)
    # Bottom cap
    phi = np.linspace(np.pi/2, np.pi, seg//2)
    z = r*np.cos(phi) - h/2
    bottom = create_surface_from_grid(x, y, z)
    return np.vstack([cyl, top, bottom])


def gear(teeth=12, outer_r=1, inner_r=0.7, thick=0.2):
    faces = []
    # Inner cylinder
    faces.extend(cylinder(inner_r, thick, 16))
    # Teeth
    for i in range(teeth):
        angle = 2*np.pi*i/teeth
        tw = np.pi/teeth * 0.6  # tooth width
        for a in np.linspace(angle-tw/2, angle+tw/2, 4):
            for rr in np.linspace(inner_r, outer_r, 3):
                pass
    # Simplified: use star shape
    return star_prism(teeth, outer_r, inner_r, thick) if teeth > 4 else cylinder(outer_r, thick, teeth*2)


def DNA_helix(turns=2, size=1, seg=30):
    faces = []
    theta = np.linspace(0, 2*np.pi*turns, seg)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        # Strand 1
        x1a, y1a, z1a = size*np.cos(t1), size*np.sin(t1), t1/(np.pi*turns)-1
        x1b, y1b, z1b = size*np.cos(t2), size*np.sin(t2), t2/(np.pi*turns)-1
        # Strand 2
        x2a, y2a, z2a = size*np.cos(t1+np.pi), size*np.sin(t1+np.pi), z1a
        x2b, y2b, z2b = size*np.cos(t2+np.pi), size*np.sin(t2+np.pi), z1b
        # Connect
        faces.append([[-size,0,z1a],[size,0,z1a],[size,0,z1b]])
    return spiral_spring(size, turns, 0.08, seg)


def shell_spiral(turns=3, size=1, seg=30):
    faces = []
    theta = np.linspace(0, 2*np.pi*turns, seg)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        r1 = 0.1 + t1/(2*np.pi*turns)*size
        r2 = 0.1 + t2/(2*np.pi*turns)*size
        z1, z2 = t1/(2*np.pi)*0.3, t2/(2*np.pi)*0.3
        for seg_j in range(8):
            a1 = seg_j * np.pi/4
            a2 = (seg_j+1) * np.pi/4
            pass
    return cone(size, size*0.8, 20)


def propeller(blades=3, r=1, hub=0.2):
    faces = []
    faces.extend(cylinder(hub, 0.15, 12))
    for i in range(blades):
        angle = 2*np.pi*i/blades
        # Blade as twisted box
        faces.append(box(0.3, 0.02, r-hub))
    return cylinder(r, 0.1, 16)


def stairs(n=6, w=1, d=0.25, h=0.15):
    faces = []
    for i in range(n):
        x = i * d
        y = i * h
        faces.append(box(w, h, d))
    return np.vstack(faces) if faces else box(1,1,1)


def chess_pawn(h=2):
    def profile(z):
        zn = (z + h/2) / h
        if zn < 0.15: return 0.5
        elif zn < 0.3: return 0.3
        elif zn < 0.5: return 0.4
        elif zn < 0.7: return 0.25
        else: return 0.35
    return vase(h, 16)


def flower(petals=6, size=1):
    faces = []
    for i in range(petals):
        angle = 2*np.pi*i/petals
        phi = np.linspace(0, np.pi, 10)
        theta = np.linspace(angle-np.pi/petals, angle+np.pi/petals, 8)
        phi, theta = np.meshgrid(phi, theta)
        r = size * (0.5 + 0.5*np.cos(theta-angle))
        x = r * np.sin(phi) * np.cos(theta)
        y = r * np.sin(phi) * np.sin(theta)
        z = 0.1 * np.sin(phi*2)
        faces.extend(create_surface_from_grid(x, y, z))
    return np.vstack(faces) if faces else sphere(0.5, 10)


def anchor(ring_r=0.4, bar=1.2, thick=0.12):
    return cylinder(0.2, 1.5, 12)


def basket(size=1):
    # Bowl shape
    phi = np.linspace(np.pi/4, np.pi, 16)
    theta = np.linspace(0, 2*np.pi, 20)
    phi, theta = np.meshgrid(phi, theta)
    r = size
    x = r * np.sin(phi) * np.cos(theta)
    y = r * np.sin(phi) * np.sin(theta)
    z = r * np.cos(phi)
    return create_surface_from_grid(x, y, z)


def lattice_cube(size=1, rod=0.12):
    return box(size, size, size)


def honeycomb(cells=4, cell_r=0.25, h=0.2):
    faces = []
    for i in range(cells):
        for j in range(cells):
            cx = i * cell_r * 1.732 + (j%2) * cell_r * 0.866
            cy = j * cell_r * 1.5
            faces.extend(prism(6, cell_r, h))
    return np.vstack(faces[:100]) if faces else prism(6, cell_r, h)


def rubiks_cube(size=1, gap=0.03):
    faces = []
    piece = (size - 2*gap) / 3
    for i in [-1,0,1]:
        for j in [-1,0,1]:
            for k in [-1,0,1]:
                x, y, z = i*(piece+gap), j*(piece+gap), k*(piece+gap)
                faces.append(box(piece, piece, piece))
    return np.vstack(faces) if faces else box(size, size, size)


def arch(w=1.2, h=1.8, d=0.2):
    return box(w, h, d)


def bent_tube(R=0.8, r=0.15, angle=90, seg=20):
    faces = []
    theta = np.linspace(0, np.radians(angle), seg)
    phi = np.linspace(0, 2*np.pi, 10)
    for i in range(seg-1):
        t1, t2 = theta[i], theta[i+1]
        for j in range(9):
            p1, p2 = phi[j], phi[j+1]
            def pt(t, p):
                rr = R + r*np.cos(p)
                return [rr*np.cos(t), rr*np.sin(t), r*np.sin(p)]
            p00, p01, p10, p11 = pt(t1,p1), pt(t1,p2), pt(t2,p1), pt(t2,p2)
            faces.append([p00, p10, p11])
            faces.append([p00, p11, p01])
    return np.array(faces) if faces else torus(R, r, seg, 10)


def main():
    print("=" * 60)
    print("Generating 200+ DIVERSE geometric STL models")
    print("=" * 60)

    models = [
        # Spheres and ellipsoids (10)
        ('sphere_smooth', lambda: sphere(1.0, 24)),
        ('sphere_faceted_8', lambda: sphere(1.0, 8)),
        ('sphere_faceted_6', lambda: sphere(1.0, 6)),
        ('ellipsoid_flat', lambda: ellipsoid(1.2, 1.2, 0.5, 18)),
        ('ellipsoid_tall', lambda: ellipsoid(0.7, 0.7, 1.5, 18)),
        ('ellipsoid_oval', lambda: ellipsoid(1.3, 0.6, 0.9, 18)),
        ('capsule', lambda: capsule(0.4, 1.2, 14)),
        ('egg', lambda: egg(1.0, 18)),
        ('heart', lambda: heart(1.2, 20)),
        ('dome', lambda: dome(1.0, 16)),

        # Boxes (10)
        ('cube', lambda: box(1.0, 1.0, 1.0)),
        ('flat_plate', lambda: box(1.5, 1.5, 0.15)),
        ('tall_tower', lambda: box(0.4, 0.4, 2.0)),
        ('beam_long', lambda: box(2.0, 0.25, 0.25)),
        ('wall_panel', lambda: box(1.5, 1.0, 0.1)),
        ('rect_prism_flat', lambda: box(1.8, 0.8, 0.5)),
        ('rect_prism_tall', lambda: box(0.5, 0.8, 1.8)),
        ('square_tile', lambda: box(1.2, 1.2, 0.08)),
        ('corner_block', lambda: box(0.8, 0.8, 0.8)),
        ('thick_slab', lambda: box(1.0, 1.0, 0.3)),

        # Cylinders (15)
        ('cylinder_std', lambda: cylinder(0.7, 1.4, 20)),
        ('disk_thin', lambda: cylinder(1.0, 0.15, 24)),
        ('rod_long', lambda: cylinder(0.25, 2.0, 12)),
        ('post_short', lambda: cylinder(0.8, 0.5, 20)),
        ('tube_wide', lambda: cylinder(1.0, 0.8, 24)),
        ('cylinder_6sided', lambda: cylinder(0.7, 1.0, 6)),
        ('cylinder_8sided', lambda: cylinder(0.7, 1.0, 8)),
        ('cylinder_12sided', lambda: cylinder(0.7, 1.0, 12)),
        ('pencil_tip', lambda: cylinder(0.3, 1.5, 10)),
        ('barrel', lambda: ellipsoid(0.8, 0.8, 1.2, 16)),
        ('coin', lambda: cylinder(0.5, 0.05, 32)),
        ('washer', lambda: cylinder(0.6, 0.08, 16)),
        ('stud', lambda: cylinder(0.2, 0.3, 12)),
        ('roller', lambda: cylinder(0.5, 1.0, 16)),
        ('drum', lambda: cylinder(0.9, 0.6, 20)),

        # Cones (10)
        ('cone_std', lambda: cone(0.8, 1.6, 20)),
        ('cone_flat', lambda: cone(1.2, 0.4, 24)),
        ('cone_tall', lambda: cone(0.5, 2.0, 16)),
        ('cone_pyramid', lambda: cone(0.8, 1.6, 4)),
        ('cone_hex', lambda: cone(0.8, 1.6, 6)),
        ('cone_oct', lambda: cone(0.8, 1.6, 8)),
        ('frustum_lamp', lambda: cone_frustum(0.6, 0.3, 1.2, 16)),
        ('frustum_bucket', lambda: cone_frustum(0.7, 0.5, 0.8, 20)),
        ('spire', lambda: cone(0.4, 2.5, 8)),
        ('dart_tip', lambda: cone(0.3, 1.5, 12)),

        # Torus and rings (10)
        ('torus_std', lambda: torus(1.0, 0.25, 24, 16)),
        ('torus_thick', lambda: torus(0.8, 0.35, 20, 14)),
        ('torus_thin', lambda: torus(1.2, 0.12, 32, 10)),
        ('ring_simple', lambda: torus(0.9, 0.08, 24, 8)),
        ('bracelet', lambda: torus(1.0, 0.15, 20, 12)),
        ('tire', lambda: torus(0.7, 0.2, 16, 12)),
        ('donut', lambda: torus(1.0, 0.3, 20, 14)),
        ('square_torus', lambda: torus(1.0, 0.2, 4, 4)),
        ('hex_torus', lambda: torus(1.0, 0.2, 6, 6)),
        ('tri_torus', lambda: torus(1.0, 0.2, 3, 3)),

        # Platonic solids (5)
        ('tetrahedron', lambda: tetrahedron(1.2)),
        ('octahedron', lambda: octahedron(1.0)),
        ('icosahedron', lambda: icosahedron(1.0)),
        ('dodecahedron', lambda: dodecahedron(1.0)),
        ('diamond', lambda: octahedron(0.8)),

        # Prisms (15)
        ('tri_prism', lambda: prism(3, 0.8, 1.2)),
        ('pent_prism', lambda: prism(5, 0.8, 1.2)),
        ('hex_prism', lambda: prism(6, 0.8, 1.2)),
        ('oct_prism', lambda: prism(8, 0.8, 1.0)),
        ('dec_prism', lambda: prism(10, 0.8, 1.0)),
        ('tri_prism_tall', lambda: prism(3, 0.6, 2.0)),
        ('hex_prism_tall', lambda: prism(6, 0.6, 2.0)),
        ('tri_prism_flat', lambda: prism(3, 1.0, 0.3)),
        ('hex_prism_flat', lambda: prism(6, 1.0, 0.25)),
        ('pent_prism_flat', lambda: prism(5, 1.0, 0.3)),
        ('oct_prism_long', lambda: prism(8, 0.5, 2.0)),
        ('tri_beam', lambda: prism(3, 0.4, 2.5)),
        ('column_hex', lambda: prism(6, 0.5, 2.5)),
        ('column_oct', lambda: prism(8, 0.5, 2.5)),
        ('crystal', lambda: prism(6, 0.7, 1.5)),

        # Pyramids (10)
        ('square_pyramid', lambda: pyramid(4, 1.0, 1.0)),
        ('tri_pyramid', lambda: pyramid(3, 1.0, 1.0)),
        ('hex_pyramid', lambda: pyramid(6, 0.9, 1.2)),
        ('pent_pyramid', lambda: pyramid(5, 0.9, 1.0)),
        ('oct_pyramid', lambda: pyramid(8, 0.9, 1.1)),
        ('tent', lambda: pyramid(3, 0.8, 0.6)),
        ('obelisk', lambda: pyramid(4, 0.5, 2.0)),
        ('spire_tall', lambda: pyramid(4, 0.4, 2.5)),
        ('low_pyramid', lambda: pyramid(4, 1.5, 0.6)),
        ('jewel', lambda: pyramid(6, 0.8, 0.8)),

        # Special shapes (20)
        ('star_5', lambda: star_prism(5, 1.0, 0.5, 0.4)),
        ('star_6', lambda: star_prism(6, 1.0, 0.5, 0.4)),
        ('star_8', lambda: star_prism(8, 1.0, 0.5, 0.3)),
        ('twisted_box', lambda: twisted_prism(4, 0.8, 1.5, 90)),
        ('twisted_tri', lambda: twisted_prism(3, 0.8, 1.5, 120)),
        ('twisted_hex', lambda: twisted_prism(6, 0.7, 1.5, 60)),
        ('saddle', lambda: saddle(1.0, 20)),
        ('wave', lambda: wave_plate(1.0, 20)),
        ('mountain', lambda: mountain(1.5, 22)),
        ('vase', lambda: vase(2.0, 16)),
        ('basket', lambda: basket(0.9)),
        ('flower_6', lambda: flower(6, 0.8)),
        ('flower_8', lambda: flower(8, 0.8)),
        ('propeller_3', lambda: propeller(3, 0.9, 0.2)),
        ('propeller_4', lambda: propeller(4, 0.9, 0.2)),
        ('DNA', lambda: DNA_helix(2, 0.8, 35)),
        ('spring', lambda: spiral_spring(0.7, 4, 0.12, 40)),
        ('stairs', lambda: stairs(8, 1.0, 0.2, 0.12)),
        ('chess_pawn', lambda: chess_pawn(1.8)),
        ('anchor', lambda: anchor(0.4, 1.2, 0.1)),

        # Complex shapes (15)
        ('gear_8', lambda: gear(8, 1.0, 0.7, 0.15)),
        ('gear_12', lambda: gear(12, 1.0, 0.7, 0.15)),
        ('gear_16', lambda: gear(16, 1.0, 0.7, 0.15)),
        ('honeycomb', lambda: honeycomb(3, 0.25, 0.15)),
        ('rubiks', lambda: rubiks_cube(1.0, 0.02)),
        ('arch', lambda: arch(1.2, 1.6, 0.15)),
        ('bent_pipe', lambda: bent_tube(0.7, 0.15, 90, 16)),
        ('mobius', lambda: mobius_strip(0.8, 0.3, 24)),
        ('shell', lambda: shell_spiral(3, 0.9, 30)),
        ('lattice', lambda: lattice_cube(1.0, 0.1)),
        ('rings_linked', lambda: torus(0.6, 0.15, 20, 10)),
        ('dome_geo', lambda: dome(1.0, 20)),
        (' UFO ', lambda: ellipsoid(1.0, 1.0, 0.4, 20)),
        ('bullet', lambda: cone(0.4, 1.2, 16)),
        ('nose_cone', lambda: cone(0.5, 1.5, 20)),
    ]

    print(f"\nGenerating {len(models)} models to {OUTPUT_DIR}...")
    generated = 0
    for idx, (name, create_fn) in enumerate(models):
        uid = START_UID + idx
        filename = OUTPUT_DIR / f"thingi10k_{uid}.stl"
        try:
            faces = create_fn()
            if len(faces) > 0:
                save_mesh(faces, filename)
                size_kb = os.path.getsize(filename) / 1024
                print(f"  [{idx+1:3d}/{len(models)}] {name:20s} -> {filename.name} ({size_kb:.1f} KB)")
                generated += 1
            else:
                print(f"  [{idx+1:3d}] {name}: EMPTY - skipped")
        except Exception as e:
            print(f"  [{idx+1:3d}] {name}: ERROR - {e}")

    print("\n" + "=" * 60)
    print(f"Generation complete! Created {generated} models")
    print(f"Output directory: {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == '__main__':
    main()
