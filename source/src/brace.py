"""Optional drop-on cross brace. World coordinates mm, flat back on bed."""
from check import *
import sys

def brace():
 # Center bridge spans the cable; side cheeks straddle the 22 mm foot rails.
 a=box(0,76,8.4,131,27,4.4,3.0)
 for x in (-50,50):
  end=box(x,76,.8,31,27,12,3)
  # slide laterally through the feet, lower over the two straight bottom rails
  width=22.24
  opening=box(x,76,-.8,width,31,7.4)
  bevel=cq.Workplane('XZ',origin=(x,91,0)).polyline([(-12.05,.5),(12.05,.5),(11.12,1.43),(-11.12,1.43)]).close().extrude(31)
  a=a.union(end.cut(opening.union(bevel)))
 return a.edges('>Z').chamfer(.6)

if __name__=='__main__':
 a=brace()
 export(a,'12_Brace','down')
 # Both handed approaches, with 7 mm lift, through the complete triangular openings.
 q=place()
 feet=[world(q['Leg'+lr]) for lr in 'LR']
 def no(a,b):
  assert sum(abs(v.Volume()) for v in a.intersect(b,clean=False).solids().vals())<.0001
 # The swept upper bound is the full width of both rails, including both support arms.
 for foot in feet:
  no(foot,box(0,76,7.8,240,27,12))
  for dz in [7,3.1,0]:
   no(foot,shift(a,z=dz))
  assert a.translate((.25,0,0)).intersect(foot).val().Volume()>.1
  assert a.translate((-.25,0,0)).intersect(foot).val().Volume()>.1
 for obj in [world(q['Deck']),world(shift(get('03_Lift'),0,-90))]:
  no(obj,a)
  no(obj,box(0,76,7.8,240,27,12))
 no(a,box(0,76,0,64,30,8.35))
 print('PASS | single brace insertion, vertical seating, both lateral stops, clear channel at centre 64 x 8.35 mm')
