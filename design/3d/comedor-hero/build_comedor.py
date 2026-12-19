"""Muebles Maden: hero dining set (counter-height square table + 8 chairs), built from referencia-comedor.jpeg.

Run headless from the project root:
  blender -b -P design/3d/comedor-hero/build_comedor.py
Writes, next to this script: comedor-hero.blend and render/preview.png; and, for the site, public/3d/comedor-hero.glb
(the model) and public/3d/comedor-hero.webp (the poster shown while it loads).

Every size is in meters and lives in the DIMENSIONS block, so the prototype is easy to tune.
Z is up. The table sits at the origin; chairs face it, two per side.
"""
import math
import os

import bmesh
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

# ---------------------------------------------------------------- DIMENSIONS (meters)
TABLE = dict(
    half=0.66,           # half of the top's width (132 cm square, counter-height set)
    bow=0.03,            # how far each edge bows out at its middle
    height=0.92,         # top surface
    apron_half=0.55, apron_h=0.10, board=0.025,
    leg=0.08,
    shelf_z=0.50, shelf_t=0.025,
    column=0.12,
)
CHAIR = dict(
    seat_h=0.66, seat=0.44, cushion_t=0.06,
    leg=0.045, back_top=1.06, rake=math.radians(8),
    stretch_low=0.18, stretch_back=0.30,
    distance=0.86,       # seat center to table center
    spread=0.34,         # the two chairs on a side sit this far either side of the middle
)


# ---------------------------------------------------------------- helpers
def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def material(name, base, rough, coat=0.0, sheen=0.0, grain=False, grain_tint=(1, 1, 1)):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*base, 1)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Coat Weight'].default_value = coat
    bsdf.inputs['Sheen Weight'].default_value = sheen
    if grain:
        # Wood grain from textures/caoba.jpg (made by make_wood_texture.py). An image, not a procedural texture,
        # so it carries over to the web model. `tint` darkens it for the darker parts (glTF baseColorFactor).
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = bpy.data.images.load(os.path.join(HERE, 'textures', 'caoba.jpg'), check_existing=True)
        mix = nt.nodes.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        mix.blend_type = 'MULTIPLY'
        mix.inputs['Factor'].default_value = 1.0
        mix.inputs['B'].default_value = (*grain_tint, 1)
        nt.links.new(tex.outputs['Color'], mix.inputs['A'])
        nt.links.new(mix.outputs['Result'], bsdf.inputs['Base Color'])
    return m


def link(obj, parent=None):
    bpy.context.collection.objects.link(obj)
    if parent:
        obj.parent = parent
    return obj


def soften(obj, width, segments=2):
    mod = obj.modifiers.new('Bevel', 'BEVEL')
    mod.width = width
    mod.segments = segments
    mod.limit_method = 'ANGLE'
    return obj


def box(name, x0, x1, y0, y1, z0, z1, mat, parent=None, bevel=0.003, segments=2):
    """Axis-aligned box from its bounds, in the parent's space."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(x1 - x0, y1 - y0, z1 - z0), verts=bm.verts)
    bmesh.ops.translate(bm, vec=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), verts=bm.verts)
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new(name, me), parent)
    me.materials.append(mat)
    if bevel:
        soften(obj, bevel, segments)
    return obj


def prism(name, outline, z0, z1, mat, parent=None, bevel=0.004, segments=3):
    """Extrude a closed 2D outline (list of (x, y)) from z0 to z1."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bottom = [bm.verts.new((x, y, z0)) for x, y in outline]
    top = [bm.verts.new((x, y, z1)) for x, y in outline]
    bm.faces.new(list(reversed(bottom)))
    bm.faces.new(top)
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((bottom[i], bottom[j], top[j], top[i]))
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new(name, me), parent)
    me.materials.append(mat)
    if bevel:
        soften(obj, bevel, segments)
    return obj


def bowed_square(half, bow, steps=16):
    """Square outline whose four sides bow outward (the table top in the photo)."""
    corners = [(-half, -half), (half, -half), (half, half), (-half, half)]
    pts = []
    for k in range(4):
        (ax, ay), (bx, by) = corners[k], corners[(k + 1) % 4]
        nx, ny = (by - ay) / (2 * half), -(bx - ax) / (2 * half)  # outward normal of this side
        for s in range(steps):
            t = s / steps
            b = bow * math.sin(math.pi * t)
            pts.append((ax + (bx - ax) * t + nx * b, ay + (by - ay) * t + ny * b))
    return pts


def curved_band(name, p0, ctrl, p1, width, thickness, mat, parent, steps=20):
    """A flat curved board: a quadratic curve in the XZ plane, given width, extruded along Y."""
    pts = []
    for s in range(steps + 1):
        t = s / steps
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * ctrl[0] + t ** 2 * p1[0]
        z = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * ctrl[1] + t ** 2 * p1[1]
        pts.append(Vector((x, z)))
    left, right = [], []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, steps)] - pts[max(i - 1, 0)]).normalized()
        nrm = Vector((-d.y, d.x)) * (width / 2)
        left.append(p + nrm)
        right.append(p - nrm)
    outline = left + list(reversed(right))
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    front = [bm.verts.new((p.x, -thickness / 2, p.y)) for p in outline]
    back = [bm.verts.new((p.x, thickness / 2, p.y)) for p in outline]
    bm.faces.new(front)
    bm.faces.new(list(reversed(back)))
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[j], front[i], back[i], back[j]))
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new(name, me), parent)
    me.materials.append(mat)
    soften(obj, 0.003)
    return obj


def empty(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    e = link(bpy.data.objects.new(name, None), parent)
    e.location = loc
    e.rotation_euler = rot
    e.empty_display_size = 0.1
    return e


# ---------------------------------------------------------------- web preparation
UV_TILE = 0.6  # meters of wood per repeat of the grain image


def finalize(obj):
    """Bake the modifiers into the mesh and lay out UVs so the grain runs along each part's longest side."""
    deps = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(obj.evaluated_get(deps))
    old = obj.data
    obj.modifiers.clear()
    obj.data = me
    me.name = obj.name
    bpy.data.meshes.remove(old)
    dims = [max(v.co[i] for v in me.vertices) - min(v.co[i] for v in me.vertices) for i in range(3)]
    bm = bmesh.new()
    bm.from_mesh(me)
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = [abs(c) for c in f.normal]
        axis = n.index(max(n))
        a, b = [i for i in range(3) if i != axis]
        u, v = (a, b) if dims[a] >= dims[b] else (b, a)  # u = along the grain = the part's longer side
        for loop in f.loops:
            loop[uv].uv = (loop.vert.co[u] / UV_TILE, loop.vert.co[v] / UV_TILE)
    bm.to_mesh(me)
    bm.free()


def finalize_tree(root):
    for o in [root, *root.children_recursive]:
        if o.type == 'MESH':
            finalize(o)


def duplicate_tree(root, name, parent=None):
    """Copy an object hierarchy; the copies share mesh data, so the web file stores each chair part once."""
    copy = root.copy()
    copy.name = root.name.replace('Silla_1', name)
    bpy.context.collection.objects.link(copy)
    copy.parent = parent
    for child in root.children:
        duplicate_tree(child, name, copy)
    return copy


# ---------------------------------------------------------------- table
def build_table(wood, wood_dark):
    t = TABLE
    root = empty('Mesa')
    h = t['half']
    top = t['height']
    # Molded top, three layers: the thin top slab, a recessed groove, then a wider lower lip.
    prism('Mesa_cubierta', bowed_square(h, t['bow']), top - 0.025, top, wood, root, bevel=0.008, segments=4)
    prism('Mesa_ranura', bowed_square(h - 0.012, t['bow']), top - 0.035, top - 0.025, wood_dark, root, bevel=0.002)
    prism('Mesa_moldura', bowed_square(h + 0.004, t['bow']), top - 0.06, top - 0.035, wood, root, bevel=0.01, segments=4)
    # Apron: four boards under the top
    a, b, ah = t['apron_half'], t['board'], t['apron_h']
    z1 = top - 0.06
    z0 = z1 - ah
    box('Mesa_faldon_N', -a, a, a - b, a, z0, z1, wood_dark, root)
    box('Mesa_faldon_S', -a, a, -a, -a + b, z0, z1, wood_dark, root)
    box('Mesa_faldon_E', a - b, a, -a, a, z0, z1, wood_dark, root)
    box('Mesa_faldon_O', -a, -a + b, -a, a, z0, z1, wood_dark, root)
    # Square legs at the apron corners
    lg = t['leg']
    for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)]):
        x, y = sx * (a - lg / 2), sy * (a - lg / 2)
        box(f'Mesa_pata_{i + 1}', x - lg / 2, x + lg / 2, y - lg / 2, y + lg / 2, 0, z1, wood, root, bevel=0.004)
    # Lower shelf between the legs
    s = a - lg
    box('Mesa_repisa', -s, s, -s, s, t['shelf_z'], t['shelf_z'] + t['shelf_t'], wood_dark, root)
    # Center column under the shelf, with four curved brackets running out to the floor on the diagonals
    c = t['column'] / 2
    box('Mesa_columna', -c, c, -c, c, 0, t['shelf_z'], wood, root)
    for k in range(4):
        arm = empty(f'Mesa_soporte_{k + 1}', rot=(0, 0, math.radians(45 + 90 * k)), parent=root)
        curved_band(f'Mesa_soporte_curvo_{k + 1}', (c, t['shelf_z'] - 0.04), (0.42, t['shelf_z'] - 0.05), (0.46, 0.03),
                    0.05, 0.035, wood, arm)
    return root


# ---------------------------------------------------------------- chair
def build_chair(name, wood, fabric):
    c = CHAIR
    root = empty(name)
    hs = c['seat'] / 2
    lg = c['leg']
    seat_top = c['seat_h']
    frame_top = seat_top - c['cushion_t']
    # Legs: front legs stop under the seat, rear legs carry the back
    fx = hs - lg / 2
    for i, sx in enumerate((-1, 1)):
        x = sx * fx
        box(f'{name}_pata_del_{i + 1}', x - lg / 2, x + lg / 2, -hs, -hs + lg, 0, frame_top, wood, root)
        box(f'{name}_pata_tras_{i + 1}', x - lg / 2, x + lg / 2, hs - lg, hs, 0, frame_top, wood, root)
    # Seat frame and upholstered cushion with a rounded, piped edge
    box(f'{name}_marco_asiento', -hs, hs, -hs, hs, frame_top - 0.07, frame_top, wood, root)
    box(f'{name}_cojin', -hs + 0.01, hs - 0.01, -hs + 0.005, hs - 0.01, frame_top, seat_top, fabric, root,
        bevel=0.022, segments=3)
    # Footrest and stretchers
    sl, sb, st = c['stretch_low'], c['stretch_back'], 0.03
    box(f'{name}_reposapies', -fx, fx, -hs, -hs + 0.035, sl - st / 2, sl + st, wood, root)
    for i, sx in enumerate((-1, 1)):
        x = sx * fx
        box(f'{name}_travesano_lat_{i + 1}', x - 0.012, x + 0.012, -hs, hs, sl - st / 2, sl + st / 2, wood, root)
    box(f'{name}_travesano_tras', -fx, fx, hs - 0.025, hs, sb - st / 2, sb + st / 2, wood, root)
    # Back: everything above the seat leans back by the rake, pivoting at the rear legs
    back = empty(f'{name}_respaldo', loc=(0, hs - lg / 2, frame_top), rot=(-c['rake'], 0, 0), parent=root)
    post_h = c['back_top'] - frame_top
    for i, sx in enumerate((-1, 1)):
        x = sx * fx
        box(f'{name}_poste_{i + 1}', x - lg / 2, x + lg / 2, -lg / 2, lg / 2, 0, post_h, wood, back)
    inner = fx - lg / 2
    # Top rail, the rail under the upholstered panel, and the panel itself
    box(f'{name}_travesano_sup', -inner, inner, -0.02, 0.02, post_h - 0.05, post_h, wood, back, bevel=0.006)
    panel_bottom = 0.155  # tall panel, the rings sit right under it
    box(f'{name}_travesano_med', -inner, inner, -0.015, 0.015, panel_bottom - 0.03, panel_bottom, wood, back)
    box(f'{name}_panel', -inner + 0.008, inner - 0.008, -0.02, 0.02, panel_bottom, post_h - 0.05, fabric, back,
        bevel=0.014, segments=3)
    # Three linked rings in a row between the seat and the panel (the cut-out motif in the photo)
    ring_z = (panel_bottom - 0.03) / 2 + 0.01
    ring_r = 0.048
    ring_step = 0.082  # center to center: less than a diameter, so neighbors overlap like links
    for i, x in enumerate((-ring_step, 0, ring_step)):
        bpy.ops.mesh.primitive_torus_add(major_radius=ring_r, minor_radius=0.011, major_segments=32, minor_segments=8,
                                         location=(0, 0, 0))
        ring = bpy.context.active_object
        ring.name = f'{name}_aro_{i + 1}'
        ring.data.materials.append(wood)
        ring.parent = back
        ring.location = (x, 0, ring_z)
        ring.rotation_euler = (math.radians(90), 0, 0)
        ring.scale = (1, 1, 1.4)  # flattened front to back, like a cut-out board
    # Small blocks tying the rings to the posts
    for i, sx in enumerate((-1, 1)):
        box(f'{name}_union_aro_{i + 1}', sx * (ring_step + ring_r), sx * inner, -0.01, 0.01, ring_z - 0.012, ring_z + 0.012,
            wood, back)
    return root


# ---------------------------------------------------------------- scene
def build():
    clear_scene()
    scene = bpy.context.scene
    # Colors read from the photo (sRGB) and converted to linear.
    wood = material('Caoba', (0.072, 0.016, 0.010), 0.32, coat=0.3, grain=True)
    wood_dark = material('Caoba_oscura', (0.032, 0.008, 0.005), 0.4, coat=0.2, grain=True, grain_tint=(0.55, 0.55, 0.55))
    fabric = material('Lino_tostado', (0.23, 0.17, 0.11), 0.9, sheen=0.3)

    finalize_tree(build_table(wood, wood_dark))
    template = build_chair('Silla_1', wood, fabric)
    finalize_tree(template)
    c = CHAIR
    n = 0
    for side in range(4):
        a = math.radians(90 * side - 90)  # -90 = front (−Y), then right, back, left
        dx, dy = math.cos(a), math.sin(a)
        tx, ty = -dy, dx  # along the side
        for off in (-c['spread'], c['spread']):
            n += 1
            chair = template if n == 1 else duplicate_tree(template, f'Silla_{n}')
            chair.location = (dx * c['distance'] + tx * off, dy * c['distance'] + ty * off, 0)
            chair.rotation_euler = (0, 0, a - math.pi / 2)

    # Camera: high three-quarter view with a corner of the table toward the viewer, as in the photo
    cam = bpy.data.objects.new('Camara', bpy.data.cameras.new('Camara'))
    scene.collection.objects.link(cam)
    cam.data.lens = 62
    cam.location = (3.55, -4.15, 3.05)
    target = empty('Camara_objetivo', loc=(0, 0, 0.5))
    track = cam.constraints.new('TRACK_TO')
    track.target = target
    scene.camera = cam

    # Lighting: soft studio, a large key from the camera side, a fill from the left, a rim from behind
    def area(name, loc, energy, size):
        light = bpy.data.objects.new(name, bpy.data.lights.new(name, 'AREA'))
        scene.collection.objects.link(light)
        light.data.energy = energy
        light.data.size = size
        light.location = loc
        tr = light.constraints.new('TRACK_TO')
        tr.target = target
    area('Luz_principal', (2.5, -3.5, 4.0), 600, 3.0)
    area('Luz_relleno', (-4.0, -2.0, 2.5), 220, 3.0)
    area('Luz_contra', (-1.0, 4.0, 3.5), 450, 2.5)
    world = bpy.data.worlds.new('Estudio')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.9, 0.88, 0.85, 1)
    world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.45
    scene.world = world

    # Render settings: transparent background so the set can sit on any page color
    for engine in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            continue
    scene.render.film_transparent = True
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1280
    scene.view_settings.view_transform = 'Standard'  # keeps the photo's saturated mahogany
    return scene


def main():
    scene = build()
    blend = os.path.join(HERE, 'comedor-hero.blend')
    bpy.context.preferences.filepaths.save_version = 0  # no .blend1 backups
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    scene.render.filepath = os.path.join(HERE, 'render', 'preview.png')
    bpy.ops.render.render(write_still=True)
    # Poster for the website: same camera as the web hero, shown while the 3D loads and when motion is off
    scene.render.image_settings.file_format = 'WEBP'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.image_settings.quality = 82
    poster = os.path.join(ROOT, 'public', '3d', 'comedor-hero.webp')
    bpy.data.images['Render Result'].save_render(filepath=poster)
    glb = os.path.join(ROOT, 'public', '3d', 'comedor-hero.glb')
    bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', export_apply=False, export_cameras=False,
                              export_lights=False)
    print('SAVED', blend, scene.render.filepath, glb)


if __name__ == '__main__':
    main()
