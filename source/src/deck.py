from locks import *
def deck(no_threads=False):
 a=box(2.5,0,0,232,78,H,15).edges('>Z').chamfer(.72).edges('<Z').chamfer(.40)
 for i,x in enumerate(xs):
  a=shift(trim(shift(a,-x),i),x)
 # integrated paired ornaments on either side of the band, no crossing bars
 for x in (-49,40.75):
  for s in [-1,1]:
   for y,w in [(16.35,7.2),(19.8,4.8),(23.25,2.5)]:
    a=a.union(box(x,y*s,12.12,w,1.92,1.18,.90).edges('>Z').chamfer(.33))
 print('blank',a.val().isValid(),flush=True)
 if no_threads:return a
 cutter=clearhole(0,0,H)
 for x,y in [(legx,lag),(-legx,lag),(-sx,sy),(sx,sy)]:
  a=a.cut(shift(cutter,x,y),clean=False)
  print(x,y,a.val().isValid(),flush=True)
 return a
if __name__=='__main__':
 a=deck()
 export(a,'01_Deck')
 cq.exporters.export(a,'render/Deck.stl',tolerance=.03,angularTolerance=.135)
