from check import *
(ROOT/"out").mkdir(exist_ok=True)
for n,mode in [(11,'Phone'),(12,'Earbuds')]:
 D=place()
 if n==12:
  del D['Slide']
  for s,lr in [(-1,'L'),(1,'R')]: D['Bud'+lr]=shift(get('08_Buds'),s*sx)
 A=cq.Assembly(name='A25M8 V6.1 '+mode)
 for name,a in D.items():
  A.add(world(a),name=name,color=cq.Color(*((.92,.29,.12) if name=='Deck' else (.14,.28,.35) if name.startswith('Leg') else (.98,.64,.11))))
 f=ROOT/'out'/('V6.1_%s_%d.step'%(mode,n))
 A.export(str(f))
 x=cq.importers.importStep(str(f))
 solids=x.solids().vals()
 assert len(solids)==n and all(o.isValid() for o in solids)
 assert any(abs(o.Volume()-get('04_Watch').val().Volume())<1e-4 for o in solids)
 print(f.name,len(solids),'valid solids, includes V6.1 Watch cap',flush=True)
