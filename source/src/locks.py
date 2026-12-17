from core import *
# A four-sector bayonet, or three on the watch. Positive angles CCW on front.
# Lock at zero. Insert with dot at paired ticks, +12 degrees on large caps, +20 on watch.
xs=[wc,0,pc]
def spec(i):
 if i==0:return 18.25,16.8,[65,161,254],20.,1.38
 return 30.,17.4,([41,125,208,320] if i==1 else [38,118,212,310]),12.,1.24
def wedge(rz,theta0,theta1):
 return zrot(cq.Workplane('XZ').polyline(rz).close().revolve(theta1-theta0,(0,0),(0,1)),theta0)
def arc(a,b,h,k,t0,t1):
 return wedge([(a,h),(b,h),(b,k),(a,k)],t0,t1)
def polar(r,a):return r*cos(radians(a)),r*sin(radians(a))
def notch(r,a,n,w,d):
 x,y=polar(r,a)
 return zrot(box(r,0,n,w,d,2,.20),a)
# local reference: ledge in tray at z=9.40..10.95, bottom of slot at 6.65
# V6.1 only changes the watch cap. Offsets in mm (outward, hook rise, lip drop).
WATCH_FIT = (0.14,0.14,0.13)
def cap(i,free=0.,extra=0.,fit=WATCH_FIT):
 r,top,angles,turn,room=spec(i)
 dr,dh,dt = fit if i == 0 else (0.,0.,0.)
 t=top+.13+extra-dt
 inner=r-2.1 if i==0 else r-1.65
 edge=r+5.62
 outer=r+3.55-free
 zweb=t-2.54
 # Front flat; print face down. Sloped interior reinforcement starts outside puck.
 prof=[(inner,t+.64),(inner,t+.18),(inner+.18,t),(r+room+free,t),
       (r+room+free,11.94),(r+room+.38+free,11.56),(outer-.33,11.56),
       (outer,11.89),(outer,zweb-.50),(edge,zweb-.50),(edge,t+.24),
       (edge-.40,t+.64)]
 # isolate the central plug path under the upper rim using a circular undercut
 # revised web on center: through opening for USB-C over whole turning sweep

 a=wedge(prof,0,360)
 # skirting cutouts always clear straps + USB-C, angular position includes the open sweep
 if i==1:
  a=a.cut(arc(r-.15,r+7,6,15.48,242,285))
 # long sector legs with short hooked feet. Each hook is supported on a 1:1 slope.
 half=6.0 if i==0 else 3.65
 for q in angles:
  leg=arc(r+room+free+.055,outer-.035+dr,7.07,12.65,q-half,q+half)
  # Body and toe advance together. Keep the 45 degree printable underside.
  hook=wedge([(outer-.5,7.07),(r+4.94-free+dr,7.07),(r+5.05-free+dr,7.18),
              (r+5.05-free+dr,8.14+dh),(r+4.05-free+dr,9.14-free+dh),(outer-.5,9.14-free+dh)],q-half,q+half)
  a=a.union(leg.union(hook))
 # finger flutes; avoid wiping the lip or guide dots
 n=24 if not i else 36
 tool=xy(0,0,10).pushPoints([polar(edge+.54,360*(j+.5)/n) for j in range(n)]).circle(1.35).extrude(12,combine=False)
 a=a.cut(tool)
 # Keep the lip continuous across the top but clip the grip at the camera edge.
 if i!=0:
  a=a.cut(box(0,48.5,4,94,35,25,2))
 # markers in the unobstructed lower sector

 a=a.cut(cyl(*polar(r+3.72,(-90 if i!=1 else 61)),t+.14,.95,1.6))

 # On underside, 1 dot on centre USB ring, 2 dots on phone ring, 3 on watch.
 for j in range(i or 3):
  a=a.cut(cyl(*polar(r+2.36,195+j*5),11.35,.56,.78))
 # Position midway through remaining axial travel for the assembly.
 return shift(a,z=(.13+dt-dh)/2) if i==0 and (dr or dh or dt) else a
def slot(i,u=0):
 r,top,angles,turn,room=spec(i)
 half=6.0 if i==0 else 3.65
 extra=1.08 if i==0 else .74
 h=half+extra
 q=angles[u]
 # hard stop at q-half. Extra angular length at entry provides positive seating.
 t0=q-half;t1=q+turn+h
 A=r+.50; B=r+3.86; D=r+5.42
 a=arc(A,B,6.65,21,t0,t1)
 b=wedge([(B-.55,6.65),(D,6.65),(D,8.46),(D-.94,9.40),(B-.55,9.40)],t0,t1)
 c=arc(A,D,6.65,21,q+turn-h,t1)
 return a.union(b).union(c)
def rough(i,mini=False):
 r,top,ang,turn,room=spec(i)
 # home plate test replicates full geometry
 a=box(0,0,0,2*r+17,78 if i else 56,H,10)
 return trim(a,i)
def trim(a,i):
 r,top,ang,turn,room=spec(i)
 # height reduction below the gripping flange, leg tracks in 4 quadrants
 # top of clamp shoulders 11.1, preserving 1.7 mm material over tab
 a=a.cut(cyl(0,0,11.12,r+5.99,12))
 # visual reference marks: open in pairs, locked one tick at north
 base=-90 if i!=1 else 61
 a=a.cut(notch(r+7.15,base,11.72,2.86,1.18))
 for theta in (base+turn-1.15,base+turn+1.15):
  a=a.cut(notch(r+7.15,theta,11.72,2.72,.68))
 l,b=pads[i];L=l-xs[i];B=b-xs[i]
 o=small if i==0 else big
 a=a.cut(capsule(L,B,o+[(o[-1][0]+.3,14)],rise))
 for j,q in enumerate(ang):
  a=a.cut(slot(i,j))
 # cable channels near band plane
 if i in (1,2):a=a.cut(box(-25,0,rise,50,27.6,20))
 if i in (0,1):a=a.cut(box(25,0,rise,50,27.6,20))
 if i==1:a=a.cut(box(0,-33,3.9,19.0,26,18,1.6)).cut(box(0,31,5.,10,9,15,2.0))
 if i==2:a=a.cut(box(33,0,4.05,25,16.,18,1))
 a=a.cut(cyl(0,0,-.1,7 if not i else 10,9))
 return a
if __name__=='__main__':
 for i,k in enumerate(['Watch','USB','Phone']):
  o=cap(i)
  export(o,'04_'+k,'down')
  t=rough(i);export(t,'07_'+k)
  export(cap(i,.125,.30),'04R_'+k,'down')
