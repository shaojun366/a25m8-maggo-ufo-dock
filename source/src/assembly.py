from check import *
(ROOT/"out").mkdir(exist_ok=True)
for n,mode in [(13,'Phone'),(12,'Earbuds')]:
 D=place(earbuds=(n==12))
 A=cq.Assembly(name='A25M8 V6.2 '+mode)
 for name,a in D.items():
  color=next(c for k,c in [('Deck','#ed502b'),('Leg','#244456'),('Key','#39b5a3'),('Screw','#ffb420'),('','#efac36')] if name.startswith(k))
  A.add(world(a),name=name,color=cq.Color(*[int(color[k:k+2],16)/255 for k in (1,3,5)]))
 f=ROOT/'out'/('V6.2_%s_%d.step'%(mode,n))
 A.export(str(f))
 solids=cq.importers.importStep(str(f)).solids().vals()
 assert len(solids)==n and all(o.isValid() for o in solids)
 assert np.allclose(sorted(x.Volume() for x in solids), sorted(x.val().Volume() for x in D.values()),rtol=1e-6)
 print(f.name,len(solids),'valid solids, volumes match',flush=True)
