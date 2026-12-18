# Run with Blender in source/ after generating the regular renders and the brace.
from pathlib import Path
import sys
sys.path.insert(0, str(Path('src').resolve()))
from show import (b, teal, transform, Matrix, pi, cc, objects, m, cam, Vector, s, d)
b.ops.wm.stl_import(filepath=str(Path('parts/12_Brace.stl').resolve()))
extra=b.context.object
extra.data.materials.append(teal)
extra.matrix_world=transform(0,76,12.8)@Matrix.Rotation(pi,4,'X')
cc.hide_render=True
for k,obj in objects.items():
 obj.matrix_world=m
 obj.hide_render=k not in ('LegL','LegR')
cam.location=Vector((-156,-315,169))+Vector((0,72,34))
cam.rotation_euler=(-Vector((-156,-315,169))).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=222
s.render.resolution_x=1020
s.render.resolution_y=736
s.cycles.samples=12
s.render.filepath=str(d/'brace.png')
b.ops.render.render(write_still=True)
