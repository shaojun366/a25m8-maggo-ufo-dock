import cadquery as cq
from math import *
p=2.8
core=4.8
maj=5.8
# one pitch of trapezoidal right hand thread. 1.08 axial rise for 1 mm radial rise
def rad(u):
 u=u%p
 return core+min(1,max(0,(min(u,p-u)-.16)/1.08))
def screwform(height,c=0,offset=0):
 # radius at (a,z) equals r(a*p/(2*pi)-z)
 def f(u):
  a=(u+offset)*2*pi/p
  return cq.Vector((rad(u)+c)*cos(a),(rad(u)+c)*sin(a),0)
 lim=[.16,1.24,1.56,2.64,2.96]
 wire=cq.Wire.assembleEdges([cq.Edge.makeSpline([f(a+(b-a)*i/16) for i in range(17)]) for a,b in zip(lim,lim[1:])])
 return cq.Workplane('XY').newObject([cq.Solid.extrudeLinearWithRotation(wire,[],(0,0,0),(0,0,height),360*height/p)])
def hole(d,c=.24):
 a=screwform(d+.8,c).translate((0,0,-.4))
 return a
def knob(length=13.2,R=9.3,h=2.8,flutes=20,delta=0):
 a=cq.Workplane('XY',origin=(0,0,-h)).circle(R).extrude(h)
 a=a.edges('%Circle').chamfer(.46)
 n=flutes
 cuts=cq.Workplane('XY',origin=(0,0,-h-.2)).pushPoints([((R+.62)*cos(2*pi*i/n),(R+.62)*sin(2*pi*i/n)) for i in range(n)]).circle(1.72).extrude(h+.4,combine=False)
 a=a.cut(cuts)
 b=screwform(length+.05,delta).translate((0,0,-.05))
 # flat base on bed, conical thread lead at the free end
 limit=cq.Workplane('XZ').polyline([(0,-1),(6.1,-1),(6.1,length-1.55),(4.55,length),(0,length)]).close().revolve(360,(0,0),(0,1))
 return a.union(b.intersect(limit))
if __name__=='__main__':
 import time
 t=time.time()
 a=knob(16.4,12.5,4.2,26)
 print(a.val().isValid(),time.time()-t,flush=True)
 b=cq.Workplane().box(18,18,12.4,centered=(True,True,False)).cut(hole(12.4))
 for i,o in enumerate([a,b]):
  print(o.val().isValid(),o.val().Volume(),time.time()-t,flush=True)
  cq.exporters.export(o,'checks/obj%d.stl'%i,tolerance=.035,angularTolerance=.14)
