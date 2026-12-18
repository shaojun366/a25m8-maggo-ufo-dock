from lay import *
C='#173444';G='#50616e';R='#bf491b';P='#f5f6f2';white='#ffffff'
img=Image.new('RGB',(2048,1480),P);d=ImageDraw.Draw(img)
def text(x,y,s,sz=30,c=C,b=False,anchor='lm'):
 ff='/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc'
 font=ImageFont.truetype(ff,sz,index=2)
 d.text((x,y),s,fill=c,font=font,anchor=anchor)
 assert d.textbbox((x,y),s,font=font,anchor=anchor)[2]<2040, s
text(62,63,'A25M8    /    V6.2    •      H2D     +     PLA BASIC',28,R,True)
text(60,147,'整套 15 件  ·  打印盘对照图',62,C,True)
text(1985,140,'色块只用于识别零件，可单色打印',29,G,False,'rm')
d.rounded_rectangle((54,228,1224,1396),radius=30,fill=white)
s=3;X=121;Y=300
d.rectangle((X,Y,X+325*s,Y+320*s),fill='#eff4f5',outline='#cad8d9',width=2)
for i,(m,(x,y)) in enumerate(zip(files,coords)):
 a=footprint(m,s)
 px=X+round(x*s-a.width/2)
 py=Y+round((320-y)*s-a.height/2)
 img.paste(colors[i],(px,py,px+a.width,py+a.height),a)
xy=[(146,42),(85,204),(206,211),(285,124),(294,53),(130,272),(259,272),(21,110),(53,110),(85,110),(117,110),(162,134),(220,134),(23,267),(23,295)]
for i,(x,y) in enumerate(xy):
 xx=X+s*x;yy=Y+s*(320-y);r=22
 if i in (11,12):d.line([xx,yy,xx,yy+48],fill=C,width=3)
 d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=C,outline=white,width=2)
 text(xx,yy-1,'%02d'%(i+1),20,white,True,'mm')
text(118,1326,'保持原方向  ·  按层打印  ·  缩放 100%  ·  关闭支撑',31,C,True)
text(1290,272,'各取一份，按编号核对',40,C,True)
data=[('01','沿用原面板','1',0),('02 – 03','左右支腿','2',1),('04','手机伸缩托','1',3),('05','手表环盖 · 收紧','1',4),('06','中盘 USB 开口盖','1',5),('07','右侧手机环盖','1',6),('08 – 09','固定支腿的旋钮','2',7),('10 – 11','固定中托的旋钮','2',9),('12 – 13','耳机短托','2',11),('14 – 15','手机托的定位齿片','2',13)]
for j,(index,title,n,k) in enumerate(data):
 y=356+j*73
 d.rounded_rectangle((1290,y-17,1301,y+17),radius=4,fill=colors[k])
 text(1324,y,index,28,G,True); text(1474,y,title,32,C,True); text(1982,y,'× '+n,30,C,True,'rm')
 d.line((1290,y+35,1982,y+35),fill='#d7dfdf',width=2)
d.rounded_rectangle((1279,1098,1993,1396),radius=24,fill='#e3edeb')
text(1310,1151,'两种托架共用同一对安装孔',35,C,True)
text(1310,1215,'手机托装 01–11 和 14、15。',31,C)
text(1310,1271,'耳机托装 01–03 和 05–13。',31,C)
text(1310,1330,'从 V6.1 升级，沿用 01、05、06 和 07。',29,G)
img.save('out/A25M8_V6.2_Map.png')
img.resize((960,694),Image.Resampling.LANCZOS).save('map.png')
