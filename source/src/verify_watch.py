from scene import *
from time import perf_counter
a=get('04_Watch')
tray=get('07_Watch')
deck=get('01_Deck')
B=fake()
puck=shift(B['Disk0'].union(B['Top0']).union(B['Button']),-wc)
band=shift(B['Band-1'],-wc)
def clear(a,b,name):
 assert abs(test(a,b,name))<.0001
assert len(a.solids().vals())==1 and a.val().isValid()
for t in (5.1,3.,1.45,.3,0.):
 clear(shift(zrot(a,20),z=t),tray,'entry z=%.2f'%t)
for u in range(21):
 o=zrot(a,u)
 clear(o,tray,'V6 Watch fixture %d deg'%u)
 clear(o,band,'band %d deg'%u)
 if u in [0,10,20]:
  clear(shift(o,wc),deck,'V6 full deck %d deg'%u)
  clear(o,puck,'reference Watch puck %d deg'%u)
for a1,part,sign in [('puck',puck,-1),('track',tray,1)]:
 clear(shift(a,z=.059*sign),part,'axial '+a1+' near limit')
 assert test(shift(a,z=.061*sign),part,'axial '+a1+' contact expected')>.0005
for deg in (0,5,10):
 v=shift(zrot(a,deg),z=1.2).intersect(tray,clean=False).solids().vals()
 print('Retained at %s deg, 1.2mm pull, interfering volume by lug (mm^3)'%deg,[round(q.Volume(),4) for q in v])
 assert len(v)==3 and all(q.Volume()>1.0 for q in v)
assert test(zrot(a,-.5),tray,'clockwise stop contact expected')>.01
print('PASS | 05 twist-on cap, V6.1. Simulation only.')
