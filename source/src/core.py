from thread import *
from pathlib import Path
import numpy as np, os, json
ROOT=Path(__file__).resolve().parents[1]; os.chdir(ROOT)
for folder in ("assets","checks","parts","builds","render"): (ROOT/folder).mkdir(exist_ok=True)
H=12.4
rise=5.4
pc=81.5;wc=-86.2
legx=50; lag=29.0
cx=41;cy=23.75
sx=21.5;sy=-30.5
R=13.2; hd=6.4; grip=5.6; datum=13.7
C=.26
U=99.; Y0=75.
theta=64
CO=cos(radians(theta));SI=sin(radians(theta))
def yz(t,n):return Y0+CO*t-SI*n,U+SI*t+CO*n
def tn(y,z):return (y-Y0)*CO+(z-U)*SI,-(y-Y0)*SI+(z-U)*CO
def world(obj):return obj.rotate((0,0,0),(1,0,0),theta).translate((0,Y0,U))
def xy(x,y,z):return cq.Workplane('XY',origin=(x,y,z))
def box(x,y,z,w,d,h,r=0):
 a=xy(x,y,z).box(w,d,h,centered=(True,True,False))
 return a.edges('|Z').fillet(r) if r else a
def cyl(x,y,z,r,h):return xy(x,y,z).circle(r).extrude(h)
def profile(seq,x,w):
 return cq.Workplane('YZ',origin=(x-w/2,0,0)).polyline(seq).close().extrude(w)
def fil(a,coords,r):
 e=[v for v in a.edges('|X').vals() if any(abs(v.Center().y-y)<.005 and abs(v.Center().z-z)<.005 for y,z in coords)]
 if not e: raise ValueError(coords)
 return a.newObject(e).fillet(r)
def zrot(a,deg):return a.rotate((0,0,0),(0,0,1),deg)
def shift(a,x=0,y=0,z=0):return a.translate((x,y,z))
def bed(a,axis='up'):
 if axis=='side':a=a.rotate((0,0,0),(0,1,0),-90)
 if axis=='down':a=a.rotate((0,0,0),(1,0,0),180)
 b=a.val().BoundingBox()
 return shift(a,-(b.xmax+b.xmin)/2,-(b.ymax+b.ymin)/2,-b.zmin)
def export(a,name,axis='up',step=True,solid=True):
 ok=a.val().isValid(); N=len(a.solids().vals()); print(name,ok,N,round(a.val().Volume(),2),flush=True)
 assert ok and (not solid or N==1)
 b=bed(a,axis)
 def stl(A,f):
  cq.exporters.export(A,f,tolerance=.022,angularTolerance=.115)
 if step:cq.exporters.export(a,'assets/'+name+'.step')
 stl(b,'parts/'+name+'.stl')
def clearhole(x,y,depth):
 # entrance relief both ends
 r=core+C
 a=hole(depth,C)
 for z,d in [(0,1),(depth,-1)]:
  a=a.union(cq.Workplane().newObject([cq.Solid.makeCone(maj+C+.48,r-.05,1.56,(0,0,z),(0,0,d))]))
 return shift(a,x,y)
def capsule(s0,s1,rs,base=0):
 if s0==s1:
  path=[(0,rs[0][1])]+rs+[(0,rs[-1][1])]
  return shift(cq.Workplane('XZ').polyline(path).close().revolve(360,(0,0),(0,1)),s0,0,base)
 w=[xy((s0+s1)/2,0,base+z).slot2D(2*r+s1-s0,2*r).val() for r,z in rs]
 return cq.Workplane().newObject([cq.Solid.makeLoft(w,ruled=True)])
pads=[(-87.2,-85.2),(0,0),(80.65,82.35)]
big=[(23.9,0),(24.65,1.8),(26.82,4.),(28.69,6.),(29.79,8.0),(30.22,9.4),(30.22,10.45),(30.35,10.60)]
small=[(14.25,0),(14.25,1.5),(16.62,4.),(17.84,6.),(18.43,8.),(18.61,9.4),(18.61,10.10),(18.75,10.25)]
def fitbody():
 # 1:1 leg seat with the same screw recess and edge details
 a=box(0,0,0,23,78,H,2).edges('>Z').chamfer(.72).edges('<Z').chamfer(.40)
 return a.cut(clearhole(0,lag,H))
