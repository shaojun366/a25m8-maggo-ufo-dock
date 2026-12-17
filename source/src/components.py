from core import *
def leg(withfoot=True):
 w=19
 top=39.26
 # lateral extrusion, min wall spine 5.6
 hook=[(-43.6,-5.6),(-43.6,15.6),(-33.85,15.6),(-33.85,12.78),(-39.26,12.78),(-39.26,0),(39.26,0),(39.26,4.8),(43.6,4.8),(43.6,-5.6)]
 a=profile(hook,0,w)
 for idx,r in [([0,1,8,9],1.7),([2,7],.85),([3],.6),([4,5,6],.32)]:
  a=fil(a,[hook[i] for i in idx],r)
 if withfoot:
  # A-frame in desk coordinates
  pts=[(1,0),(1,6.6),(18,6.6),yz(-40.8,-4.6),yz(12,-4.6),(141,6.6),(150,6.6),(150,0)]
  inner=[(32,6.6),yz(-38.0,-15.2),yz(-1,-12.2),(129,6.6)]
  def extr(P):
   return profile(P,0,w).translate((0,-Y0,-U)).rotate((0,0,0),(1,0,0),-theta)
  b=extr(pts)
  b=fil(b,[tn(*pts[k]) for k in [1,6]],2.55)
  b=fil(b,[tn(*pts[k]) for k in [2,5]],4.7)
  c=profile([tn(*p) for p in inner],0,w+2)
  c=fil(c,[tn(*p) for p in inner],5)
  a=a.union(b.cut(c))
  a=fil(a,[(v.Center().y,v.Center().z) for v in a.edges('|X').vals() if abs(v.Center().z+5.6)<.01 and -41.3<v.Center().y<15],3.0)
 # horizontal teardrop screw relief permits support-free bridging
 d=6.13
 v=cyl(0,lag,-9,d,11)
 v=v.union(xy(0,lag,-9).polyline([(-5.96,1.3),(-6.48,-.4),(0,-5.13),(6.48,-.4),(5.96,1.3)]).close().extrude(11))
 # side print, +X is up
 v=v.union(xy(0,lag,-9).polyline([(4,4.46),(7.62,1.04),(7.62,-1.04),(4,-4.46)]).close().extrude(11))
 a=a.cut(v)
 return a
def slider():
 a=box(0,68.0,-grip,2*sx+20.4,11.4,grip,3.25)
 for s in [-1,1]:
  x=s*sx
  b=box(x,34.15,-grip,20.4,79.1,grip,3.25)
  # 56.5..90, readings from tray bottom edge
  b=b.cut(xy(x,42.75,-7).slot2D(33.5+12.18,12.18,90).extrude(9))
  # index cuts on outer rails every 5 mm, larger cut at 80
  for dist in [60,65,70,75,80,85,90]:
   y=dist-39
   b=b.cut(cyl(x+s*10.45,y,-6,1.30 if dist==80 else .87,7))
  # the web connects the rails above the cable entry
  u=box(x,-2.7,-.45,20.4,5.4,36.8,2.15)
  # 45-degree toe, self supporting, with a flat inner face
  w=profile([(-3,31.6),(.3,31.6),(6.2,37.5),(6.2,39.4),(5.4,40.2),(-3,40.2)],x,18)
  w=fil(w,[(6.2,37.5),(6.2,39.4)],.7)
  u=u.union(box(x,-2.7,31,20.4,5.4,9.2,2.15))
  u=u.union(profile([(-1,0),(4.8,0),(0,4.8),(-1,4.8)],x,15.6))
  b=b.union(u).union(w)
  a=a.union(b).cut(xy(x,42.75,-7).slot2D(33.5+12.18,12.18,90).extrude(9))

 return a
def shoe():
 pts=[(-20.9,0),(-39.36,0),(-39.36,18.99),(-26,18.99),(-26,43),(-20.8,43),(-20.8,46.35),(-31.35,46.35),(-31.35,23.4),(-44.8,23.4),(-44.8,-5.6),(-20.9,-5.6)]
 a=profile(pts,0,19)
 for i,r in [([0,11,3,5,6,7],1.46),([9,10],2.4),([1,2],.43),([8],3.2)]:
  a=fil(a,[pts[j] for j in i],r)
 hole=cyl(0,sy,-6.3,6.14,7.2).union(xy(0,sy,-6.3).polyline([(4,4.5),(7.62,1.04),(7.62,-1.04),(4,-4.5)]).close().extrude(7.2))
 return a.cut(hole)
def screw(size,idx):
 # gap family S = loose, M = std, L = tighter
 a=knob(length=size,delta=(idx-2)*.10)
 # code on cap face using shallow dots (support-free)
 for i in range(idx):
  a=a.cut(cyl((i-(idx-1)/2)*3.9,0,-hd-.1,1.15,.54))
 return a
def coupons():
 export(leg(False),'09_TestHook','side')
 export(shift(slider(),-sx).intersect(box(0,42.75,-8,22,59,10)),'10_TestSlot')
def make():
 coupons()
 export(leg(),'02_Foot','side')
 export(shoe(),'08_Buds','side')
 export(slider(),'03_Lift')
 export(fitbody(),'06_TestRail')
 for i,k in enumerate('SML',1):
  export(screw(14.6,i),'05_Rear_'+k)
if __name__=='__main__': make()
