from check import *
def dummy(x,h,r):
 pts=[(0,5.4),(r*.44,5.4)]+[(.44*r+.56*r*sin(i*pi/32),5.4+(h-1.2)*(1-cos(i*pi/32))) for i in range(1,17)]+[(r,5.4+h-.7),(r-.42,5.4+h-.35),(0,5.4+h-.35)]
 a=cq.Workplane('XZ').polyline(pts).close().revolve(360,(0,0),(0,1))
 return shift(a,x)
def fake():
 a={}
 for i,(x,h,r) in enumerate([(wc,11.4,18.25),(0,12,30),(pc,12,30)]):
  a['Disk%d'%i]=dummy(x,h,r)
  a['Top%d'%i]=cyl(x,0,5.4+h-.35,r-.62,.35)
 a['Button']=cyl(wc,0,16.8,13,.62)
 for s,x in [(-1,wc),(1,pc)]:a['Band'+str(s)]=box(x*.5,0,6.95,abs(x)-30,24.8,3.3,.75)
 # plug + strain relief
 a['Plug']=box(0,-39.75,7.7,12,21.5,7.1,1.3)
 return a
def scene():
 D=place()
 D.update(fake())
 D.update({k:o for k,o in place(True).items() if k.startswith('Bud')})
 D['TestHook']=shift(get('09_TestHook_M'),legx)
 for tag,obj in D.items():
  cq.exporters.export(obj,'render/'+tag+'.stl',tolerance=.026,angularTolerance=.12)
if __name__=='__main__':scene()
