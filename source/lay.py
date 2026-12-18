from geometry import *
from scipy import ndimage as nd
files=['01_Deck','02_Foot','02_Foot','03_Lift','04_Watch','04_USB','04_Phone']+['05_Rear_M']*4+['08_Buds']*2+['11_Pawl']*2
names=['01_Deck','02_Foot_L','03_Foot_R','04_Phone_Lift','05_Ring_Watch','06_Ring_USB','07_Ring_Phone','08_Screw_Foot_L_M','09_Screw_Foot_R_M','10_Screw_Lift_L_M','11_Screw_Lift_R_M','12_Earbud_L','13_Earbud_R','14_Key_L','15_Key_R']
coords=[(146,46.5),(95,217),(216,224),(285,131),(294,53),(130,272),(259,272),(21,110),(53,110),(85,110),(117,110),(162,110),(220,110),(23,267),(23,295)]
colors=['#eb653a','#224859','#224859','#e29c22','#1a8b76','#1a8b76','#1a8b76']+['#7c6d9b']*4+['#3e7fad']*2+['#209d93']*2
def show(scale=3,save='test.png'):
 pic=Image.new('RGB',(350*scale,320*scale),'#fffefa')
 p=np.zeros((320*scale,350*scale),dtype=np.uint8)
 for i,((x,y),m) in enumerate(zip(coords,files)):
  g=footprint(m,scale)
  a,b=round(x*scale-g.width/2),round((320-y)*scale-g.height/2)
  pic.paste(colors[i],(a,b,a+g.width,b+g.height),g)
  fresh=np.asarray(g)>0
  crop=p[b:b+g.height,a:a+g.width]
  if i:
   r=nd.distance_transform_edt(p==0)[b:b+g.height,a:a+g.width]
   gap=r[fresh].min()/scale
   n=np.unique(crop[fresh]);print(i+1,m,round(gap,2),n.tolist())
  crop[fresh]=i+1
 pic.save(save)
if __name__=='__main__':show()
