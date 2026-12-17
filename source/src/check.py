from components import *
from functools import lru_cache
from locks import *
names=['Watch','USB','Phone']
@lru_cache(None)
def get(s):return cq.importers.importStep('assets/'+s+'.step')
def bolt(front=False,code='M'):
 assert not front
 z=-grip
 return shift(zrot(get('05_Rear_'+code),((z-.05+.4)/p*360)%360),0,0,z)
def test(a,b,name,lim=.0005):
 v=a.intersect(b,clean=False)
 total=sum(x.Volume() for x in v.solids().vals())
 good=abs(total)<lim
 if 'verify hook' in name:
  good=total>1
  print(name,'PASS' if good else 'FAIL',round(total,4),flush=True)
 else:
  print(name,'OK' if good else 'COLLISION',round(total,5),[tuple(round(p,2) for p in x.Center().toTuple()) for x in v.solids().vals()[:3]],flush=True)
 return total
def place():
 D={'Deck':get('01_Deck'),'Slide':shift(get('03_Lift'),0,-80)}
 for i,k in enumerate(names): D['Cap'+k]=shift(get('04_'+k),xs[i])
 for s,lr in [(-1,'L'),(1,'R')]:
  D['Leg'+lr]=shift(get('02_Foot'),s*legx)
  for x,y,suf in [(legx,lag,'F'),(sx,sy,'A')]:
   D['Screw'+lr+suf]=shift(bolt(),s*x,y)
 return D
