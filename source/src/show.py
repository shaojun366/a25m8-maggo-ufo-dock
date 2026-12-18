import bpy as b
from mathutils import Vector,Matrix
from math import *
from pathlib import Path
import os,sys
d=Path.cwd()/'render'
s=b.context.scene
b.ops.object.select_all(action='SELECT')
b.ops.object.delete()
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.max_bounces=4
s.cycles.use_denoising=False;s.render.resolution_percentage=100
s.render.threads_mode='FIXED';s.render.threads=2
s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.72,.79,.87,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.54
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
def mat(n,col,r=.43,m=0):
 a=b.data.materials.new(n);a.use_nodes=True
 pr=a.node_tree.nodes.get('Principled BSDF')
 pr.inputs['Base Color'].default_value=(*[pow(int(col[k:k+2],16)/255,2.2) for k in [0,2,4]],1)
 pr.inputs['Roughness'].default_value=r;pr.inputs['Metallic'].default_value=m
 return a
teal=mat('Jade','38C7AE'); ink=mat('Petrol','244456'); coral=mat('Poppy','ED502B'); gold=mat('Saffron','FFB420')
ivory=mat('Ivory','F6F2EE'); pearl=mat('Pearl','D7DDD9');dust=mat('Mist','D7DFDE');smoke=mat('Smoke','536573')
def light(l,size,power,tint=(1,1,1)):
 b.ops.object.light_add(type='AREA',location=l)
 ob=b.context.object;ob.data.energy=power*1000;ob.data.size=size;ob.data.color=tint
 ob.rotation_euler=(Vector((0,60,95))-ob.location).to_track_quat('-Z','Y').to_euler()
light((-235,-140,375),255,1800,(1,.944,.87))
light((275,-75,240),230,790,(.84,.92,1))
light((55,375,360),195,2120)
b.ops.mesh.primitive_plane_add(size=4000,location=(0,0,-.045));floor=b.context.object;floor.data.materials.append(dust)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=3000
def transform(x,y,z):
 return Matrix.Translation((x,y,z))
m=transform(0,75,99)@Matrix.Rotation(radians(64),4,'X')
objects={}
for f in sorted(d.glob('*.stl')):
 n=f.stem
 if n=='TestRail':continue
 b.ops.wm.stl_import(filepath=str(f))
 obj=b.context.object;objects[n]=obj
 a=next((v for k,v in [('Key',teal),('TestHook',ink),('TestRail',coral),('Leg',ink),('Slide',gold),('Deck',coral),('Yoke',ink),('Cap',gold),('Screw',gold),('Top',ivory),('Button',pearl),('Disk',pearl),('Band',ivory),('Bud',gold),('Plug',pearl)] if k in n),ivory)
 obj.data.materials.append(a)
def cable():
 z=b.data.curves.new('cord','CURVE');z.dimensions='3D';z.bevel_depth=1.83;z.bevel_resolution=5;z.resolution_u=18
 c=z.splines.new('BEZIER')
 pts=[(0,43.1,59.2),(0,39.1,50.),(0,37,39),(0,40,25),(0,54,11),(0,88,3),(0,156,2),(8,196,2)]
 c.bezier_points.add(len(pts)-1)
 for p,co in zip(c.bezier_points,pts):
  p.co=co;p.handle_left_type='AUTO';p.handle_right_type='AUTO'
 obj=b.data.objects.new('cord',z);b.context.collection.objects.link(obj);obj.data.materials.append(ivory)
 return obj
cc=cable()
def show(n,view,target,span,size,kind='all',quality=12):
 for k,obj in objects.items():
  obj.matrix_world=m
  obj.hide_render=k.startswith(('Bud','Test'))
  if kind=='exploded':
   if k.startswith('Cap'):obj.matrix_world=m@transform(0,0,47)
   if k=='Plug':obj.hide_render=True
   if k.startswith(('Slide','Screw','Leg','Key')):obj.hide_render=True
  if kind=='buds':
   if k.startswith('Bud'):obj.hide_render=False
   if k.startswith(('Slide','Key')):obj.hide_render=True
   if k in ('ScrewLA','ScrewRA'):obj.matrix_world=m@transform(0,0,2.4)
  if kind=='test':
   obj.hide_render=k not in ['TestHook','Deck','ScrewRF']
   if k=='TestHook':obj.matrix_world=m@transform(0,0,-13)
   if k=='ScrewRF':obj.matrix_world=m@transform(0,0,-36)
  if kind=='back':
   if k.startswith('Screw'):obj.matrix_world=m@transform(0,0,-27)
   if k.startswith('Key'):obj.matrix_world=m@transform(0,0,-12)
  if kind=='rack':
   obj.hide_render=not k.startswith(('Key','Slide','ScrewLA','ScrewRA'))
   if k.startswith('Screw'):obj.matrix_world=m@transform(0,0,-35)
   if k.startswith('Key'):obj.matrix_world=m@transform(0,0,-13)
 cc.hide_render=kind in ('test','exploded','rack','back')
 floor.hide_render=kind in ('test','rack')
 cam.location=Vector(view)+Vector(target)
 cam.rotation_euler=(-Vector(view)).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=span
 s.render.resolution_x,s.render.resolution_y=size;s.cycles.samples=quality
 s.render.filepath=str(d/(n+'.png'));b.ops.render.render(write_still=True)
if __name__ == '__main__':
 show('rack',(-330,530,155),(0,64,57),140,(1110,770),'rack',12)
 show('back',(-237,585,108),(1,79,76),327,(1410,948),'back',12)
 show('hero',(214,-650,230),(1,65,81),316,(1440,964),quality=12)
 show('test',(230,390,-80),(48,89,91),161,(866,738),'test',10)
 show('buds',(-205,-520,215),(0,63,78),330,(950,624),'buds',10)
 show('section',(270,-610,670),(0,44,110),318,(1410,796),'exploded',14)
