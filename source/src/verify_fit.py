"""Mechanical checks against the frozen V6.1 STEP panel and the reference charger."""
from scene import *
import itertools
def thread_clearance(grade,pad,x,y):
 # Check phase identity of both helixes, and the outer envelope against
 # opposing pockets. Far less sensitive to OCC near-parallel spline faces.
 base=-grip-pad
 phi=(base-.05+.4)/p*360
 length=shaft+base
 assert 0<length<H and length-1.56-1.55>4.5
 t=np.linspace(0,2*p,721)
 zs=np.linspace(0,length,101)
 gap=min(rad(u-z-.4)+C-rad(u-phi*p/360-z+base-.05)-deltas[grade]
         for u in t for z in zs)
 print(grade,'thread radius clearance', round(gap,3),'mm | axial depth',round(length,2),'mm')
 assert gap>=.155
 # Deck and accessories have different local frames. The bore geometry
 # is identical at each centre. Check a full turn's external envelope
 # at each clamped interface rather than one phase of the knurl.
 return shift(cyl(0,0,base-6.4,13.2,6.4).union(cyl(0,0,base,maj+deltas[grade],shaft)),x,y)

failures=[]
def expect(a,b,label,stop=False):
 v=sum(abs(s.Volume()) for s in a.intersect(b,clean=False).solids().vals())
 if (stop and v<.005) or (not stop and v>.0001):
  failures.append((label,v))
  print('FAIL',label,round(v,5),flush=True)
 elif stop:
  print('PASS',label,'stop contact mm3',round(v,4),flush=True)
 return v
def paircheck(D,what):
 def sep(a,b):
  return any(getattr(a,c+'min')>=getattr(b,c+'max')+.001 or getattr(a,c+'max')<=getattr(b,c+'min')-.001 for c in 'xyz')
 bb={k:a.val().BoundingBox() for k,a in D.items()}
 n=0
 for i,j in itertools.combinations(D,2):
  if 'Deck' in (i,j) and (i+j).count('Screw'):continue
  if not sep(bb[i],bb[j]):
   n+=1
   expect(D[i],D[j],what+' '+i+' / '+j)
 print(what,len(D),'parts',n,'pairs tested after bounding-box filter',len(failures),'failures',flush=True)
def run():
 a=place()
 b=place(True)
 panel=a['Deck']
 puck=fake()
 print('Nominal CAD checks | mm | V6.2',flush=True)
 for c,ass in enumerate([a,b]):
  for letter,sign in [('R',1),('L',-1)]:
   for anchor,x,y,h in [('F',legx,lag,0),('A',sx,sy,0 if c else pad_h)]:
    ass['Screw'+letter+anchor]=thread_clearance('T',h,sign*x,y)
 for k in 'MTR':
  leg=get('02_Foot'+('' if k=='M' else '_'+k))
  for side in [-1,1]:
   for x in [50,64,82,103,116]:
    expect(panel,shift(leg,side*x),'guide '+k+' x='+str(side*x))
  gauge=get('09_TestHook_'+k)
  expect(panel,shift(gauge,legx),'gauge '+k)
  d,e=fits[k]
  expect(panel,shift(gauge,legx,0,-d+.01),'hook before contact '+k)
  expect(panel,shift(gauge,legx,0,-d-.03),'hook after limit '+k,True)
  expect(panel,shift(gauge,legx,e/2+.03),'vertical limit '+k,True)
  v=get('05_Rear_'+k).val()
  print(k,'screw volume',round(v.Volume(),3),'height',round(v.BoundingBox().zlen,3),flush=True)
  assert v.Volume()>4450 and abs(v.BoundingBox().zlen-22.2)<.02
  for pad,x,y in [(0,legx,lag),(pad_h,sx,sy)]:
   s=thread_clearance(k,pad,x,y)
   if not pad:expect(s,shift(leg,x),'foot bore '+k)
   else:expect(s,a['KeyR'],'pad bore '+k)
 print('Leg and screw checks complete',len(failures),'failures',flush=True)
 for dist in positions:
  slide=shift(get('03_Lift'),0,-dist)
  expect(slide,panel,'rack to deck '+str(dist))
  expect(slide,puck['Plug'],'plug '+str(dist))
  for side in ['L','R']:
   K=a['Key'+side]
   expect(slide,K,'seated '+side+str(dist))
   expect(slide,shift(K,0,.48),'rack load stop '+side+str(dist),True)
   expect(slide,shift(K,0,-.48),'rack reverse stop '+side+str(dist),True)
   expect(slide,a['Screw'+side+'A'],'through slot '+side+str(dist))
   expect(slide,a['Leg'+side],'leg clearance '+side+str(dist))
   if dist<max(positions):expect(shift(slide,0,-2.5),shift(K,0,0,-1.4),'half-turn released '+side+str(dist))
  floor=world(slide).val().BoundingBox().zmin
  assert floor>0
  print('Position',dist,'desk clearance',round(floor,2),'mm',len(failures),'failures',flush=True)
 for k in ['L','R']:
  for angle in [0,6,12]:
   expect(b['Screw'+k+'A'],zrot(b['CapUSB'],angle),'USB sweep at '+str(angle)+' deg '+k)
 for k in ('LegL','LegR','ScrewLA','ScrewRA','ScrewLF','ScrewRF','Slide','KeyR','KeyL'):
  for j in ['Plug','Band-1','Band1','Disk0','Disk1','Disk2']:
   expect(a[k],puck[j],k+' '+j)
 paircheck(a,'phone 80')
 paircheck(b,'earbuds')
 assert not failures, failures
 print('PASS. Simulation only. No allowance for warpage, friction, creep or actual loads.')
if __name__=='__main__': run()
