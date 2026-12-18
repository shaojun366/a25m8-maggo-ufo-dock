from core import *

# All gaps for the panel here are total clearances in mm, not offsets per face.
# Letters describe mechanical fits, not hardware thread sizes.
fits = {'T': (.10, .16), 'M': (.16, .24), 'R': (.24, .34)}
positions = tuple(range(55, 91, 5))
tooth_z = 1.12
pad_h = 2.40
hole_r = 6.06
slot_d = 12.16
lead = .56
shaft = 15.80
deltas = {'R': 0., 'M': .07, 'T': .10}

def leg(withfoot=True,grade='M'):
 w=22
 depth,span=fits[grade]
 edge=39+span/2
 inside=H+depth
 # Side-on C rail, full width even on the test gauge.
 hook=[(-43.6,-5.6),(-43.6,16.0),(-33.85,16.0),(-33.85,inside),(-edge,inside),
       (-edge,0),(edge,0),(edge,5.4),(43.6,5.4),(43.6,-5.6)]
 a=profile(hook,0,w)
 for idx,r in [([0,1,8,9],1.7),([2,7],.85),([3],.6),([4,5,6],.26)]:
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

 # 45 degree reliefs near either end keep first-layer flare off the seats.
 for side in (-1,1):
  for sygn in (-1,1):
   e=sygn*edge
   tri=[(side*(w/2-lead),e),(side*(w/2+.1),e+sygn*(lead+.1)),(side*(w/2+.1),e-sygn*1.15)]
   a=a.cut(xy(0,0,-.18).polyline(tri).close().extrude(inside+.38 if sygn<0 else 6))
  # ease only the inside of the lower lip
  tri=[(side*(w/2-lead),inside),(side*(w/2+.1),inside+lead+.1),(side*(w/2+.1),inside-.32)]
  a=a.cut(cq.Workplane('XZ',origin=(0,-33,0)).polyline(tri).close().extrude(6.25))
 # One smooth clearance bore with a printable roof on the +X side.
 a=a.cut(side_bore(lag))
 # Dots at the bottom edge identify the fit. They face away from the panel.
 for j in range('RMT'.index(grade)+1):
  a=a.cut(cq.Workplane('XZ',origin=(0,-43.8,0)).center(-5+3*j,7.8).circle(.85).extrude(-.85))
 return a

def side_bore(y):
 v=cyl(0,y,-8,hole_r,10)
 # tangents at 45 degrees, 1.8 mm bridge across the crown
 peak=hole_r*sqrt(2)-.90
 roof=xy(0,y,-8).polyline([(3.9,4.10),(peak,.90),(peak,-.90),(3.9,-4.10)]).close().extrude(10)
 return v.union(roof)

def slots(x):
 ends=[positions[0]+sy-.55, positions[-1]+sy+.55]
 return xy(x,sum(ends)/2,-7).slot2D(ends[1]-ends[0]+slot_d,slot_d,90).extrude(9)

def grooves(x):
 # A short bridge across each downward-facing groove. Extra depth avoids bottoming.
 result=[]
 for j in range(len(positions)+1):
  y=positions[0]+sy-2.5+5*j
  face=-grip
  result.append(profile([(y-1.32,face-.12),(y+1.32,face-.12),(y+.96,face+1.44),(y-.96,face+1.44)],x,24).val())
 return cq.Workplane().newObject([cq.Compound.makeCompound(result)])

def keyplate():
 # Print flat, ribs up. Each of four pads bears on a rack beside the slot.
 a=box(0,0,0,21.8,18.4,pad_h,2.3).edges('<Z').chamfer(.28)
 a=a.cut(cyl(0,0,-.2,hole_r,4))
 for x in (-8.5,8.5):
  for y in (-2.5,2.5):
   a=a.union(profile([(y-1.02,pad_h-.08),(y+1.02,pad_h-.08),
                      (y+.74,pad_h+tooth_z),(y-.74,pad_h+tooth_z)],x,3.8))
 return a

def slider():
 a=box(0,68.0,-grip,2*sx+22.4,11.4,grip,3.25)
 for s in [-1,1]:
  x=s*sx
  b=box(x,34.15,-grip,22.4,79.1,grip,3.25)
  # Align these edge ticks with the bottom of the deck.
  for dist in positions:
   y=dist-39
   b=b.cut(cyl(x+s*11.4,y,-6,1.16 if dist==80 else .74,7))
  # the web connects the rails above the cable entry
  u=box(x,-2.7,-.45,20.4,5.4,36.8,2.15)
  # 45-degree toe, self supporting, with a flat inner face
  w=profile([(-3,31.6),(.3,31.6),(6.2,37.5),(6.2,39.4),(5.4,40.2),(-3,40.2)],x,18)
  w=fil(w,[(6.2,37.5),(6.2,39.4)],.7)
  u=u.union(box(x,-2.7,31,20.4,5.4,9.2,2.15))
  u=u.union(profile([(-1,0),(4.8,0),(0,4.8),(-1,4.8)],x,15.6))
  b=b.union(u).union(w)

  a=a.union(b).cut(slots(x)).cut(grooves(x))
 return a

def shoe():
 # A second bearing surface under the 78 mm edge prevents the short tray from twisting.
 pts=[(-20.9,0),(-39.12,0),(-39.12,12.56),(-36.45,12.56),(-36.45,18.99),
      (-26,18.99),(-26,43),(-20.8,43),(-20.8,46.35),(-31.35,46.35),
      (-31.35,23.4),(-44.8,23.4),(-44.8,-5.6),(-20.9,-5.6)]
 a=profile(pts,0,19)
 for i,r in [([0,13,5,7,8,9],1.46),([11,12],2.4),([1,2],.26),([3,4],.53),([10],3.2)]:
  a=fil(a,[pts[j] for j in i],r)
 return a.cut(side_bore(sy))

def screw(code='M'):
 # Shape the head independently from the V6-compatible thread form and axis.
 a=knob(length=shaft,R=R,h=hd,flutes=18,delta=deltas[code])
 n='RMT'.index(code)+1
 for i in range(n):
  a=a.cut(cyl((i-(n-1)/2)*3.7,0,-hd-.1,1.08,.58))
 return a

def gauge_rail():
 return shift(slider(),-sx).intersect(box(0,42.0,-8,23,58,10))

def make():
 export(fitbody(),'06_TestRail')
 export(leg(),'02_Foot','side')
 export(screw(),'05_Rear_M')
 export(keyplate(),'11_Pawl')
 export(slider(),'03_Lift')
 export(shoe(),'08_Buds','side')
 export(gauge_rail(),'10_TestSlot')
 for k in 'MRT':
  export(leg(False,k),'09_TestHook_'+k,'side')
  if k!='M':
   export(leg(True,k),'02_Foot_'+k,'side')
   export(screw(k),'05_Rear_'+k)
if __name__=='__main__': make()
