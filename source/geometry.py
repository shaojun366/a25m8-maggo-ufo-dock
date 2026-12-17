from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,lib3mf as m,os,json,sys,zipfile,io,functools,math
HERE=Path(__file__).resolve().parent

w=m.get_wrapper()
@functools.lru_cache(None)
def mesh(n):
 p=np.frombuffer((HERE/'parts'/(n+'.stl')).read_bytes(),dtype=[('n','<3f4'),('p','<9f4'),('end','<u2')],offset=84)['p'].reshape(-1,3).copy()
 p[np.abs(p)<1.e-6]=0
 v,t=np.unique(p,axis=0,return_inverse=True)
 return v,t.reshape(-1,3)
@functools.lru_cache(None)
def footprint(n,scale=3):
 v,t=mesh(n)
 d=np.ptp(v,axis=0)
 pic=Image.new('L',(int(d[0]*scale+2),int(d[1]*scale+2)))
 dr=ImageDraw.Draw(pic)
 p=np.round((v[:,:2]-v[:,:2].min(axis=0))*scale).astype(int)
 p[:,1]=pic.height-1-p[:,1]
 for f in p[t]:dr.polygon(f.flatten().tolist(),fill=255)
 return pic
if __name__=='__main__':
 a=Image.new('L',(840,560))
 a.paste(footprint('02_Foot'),(0,0));a.paste(footprint('03_Lift'),(440,0));a.paste(footprint('08_Buds'),(445,320))
 a.save('shapes.png')
