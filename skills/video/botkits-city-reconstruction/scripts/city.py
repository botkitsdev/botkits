"""Run with Blender 4.2+ in background mode. Uses Blender's bundled Python."""
import json
import sys
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector

if not bpy.app.background or '--' not in sys.argv or len(sys.argv)-sys.argv.index('--') != 3:
    raise SystemExit('Use blender -b --factory-startup --python-exit-code 1 -P scripts/city.py -- site.json out.blend')
source, out = map(Path, sys.argv[-2:])
if out.exists() or out.suffix != '.blend':
    raise ValueError('Choose an unused .blend path')
site = json.loads(source.read_text())
scene = bpy.context.scene
for obj in list(scene.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
scene.unit_settings.system = 'METRIC'
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, 192
for name, points in site['traces_m'].items():
    if points[0] == points[-1]:
        points = points[:-1]
    z, height = site['levels'][name]
    n = len(points)
    if n < 3 or height <= 0:
        raise ValueError('Expected polygon and positive height for ' + name)
    mesh = bpy.data.meshes.new(name)
    faces = [list(reversed(range(n))), list(range(n, 2*n))]
    for i in range(n):
        j = (i+1) % n
        faces.append((i, j, j+n, i+n))
    mesh.from_pydata([(x,y,h) for h in (z,z+height) for x,y in points], [], faces)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    obj['evidence'] = site.get('sources', {}).get(name, 'proxy')
bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
cam.data.clip_end = 10000
cam.data.sensor_width = 36
start, end = site['views']
for f in range(1,193):
    t = (f-1)/191
    u = t*t*2 if t < .25 else .75-(1-t)**2*2 if t > .75 else t-.125
    eye, aim = [Vector(a).lerp(Vector(b), u/.75) for a,b in zip(start[:2],end[:2])]
    cam.location = eye
    cam.rotation_euler = (aim-eye).to_track_quat('-Z','Y').to_euler()
    cam.data.lens = start[2] + (end[2]-start[2])*u/.75
    for prop in ('location','rotation_euler'):
        cam.keyframe_insert(data_path=prop, frame=f)
    cam.data.keyframe_insert(data_path='lens', frame=f)
bpy.ops.object.light_add(type='SUN', rotation=(.9,-.6,0))
bpy.context.object.data.energy = 3
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out.resolve()))
