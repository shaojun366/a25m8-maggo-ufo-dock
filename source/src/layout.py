import os,fitz, pathlib,math,subprocess
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
D=fitz.open()
ink='#183848';dim='#506876';red='#CE4420';bg='#F4F6F6';warm='#FFF2DC';light='#D4DDDE';dark='#122D3C';white='#FFFFFF';gold='#FBBD43'
def rgb(c):return tuple(int(c[1+i*2:3+i*2],16)/255 for i in range(3))
def page(w=595,h=842):
 global P,W,H
 W,H=w,h;P=D.new_page(width=w,height=h)
 for style in ['Regular','Bold']:
  P.insert_font(fontname=style,fontfile='checks/'+style+'.otf')
def text(x,y,st,size=11,c=ink,b=False):
 font='Bold' if b else 'Regular'
 tw=F[font].text_length(st,fontsize=size)
 if x+tw>W-16:print('margin',st,tw,x)
 P.insert_text((x,y),st,fontname=font,fontsize=size,color=rgb(c))
 return x+tw
def row(x,y,lines,size=11,c=ink,dy=19):
 for i,st in enumerate(lines.split('|')):text(x,y+i*dy,st,size,c)
def line(x,y,a,b,c=light,w=.85,d=None):
 P.draw_line((x,y),(a,b),color=rgb(c),width=w,dashes=d)
def box(x,y,w,h,c):P.draw_rect((x,y,x+w,y+h),fill=rgb(c),color=None)
def heading(idx,topic,title):
 page();box(0,0,595,6,red)
 text(34,34,'A25M8    /    V6.1',10,red,True);text(144,34,topic,10,dim,True)
 line(34,48,561,48)
 text(32,90,title,25,ink,True)
 line(34,794,561,794)
 text(34,817,'MagGo UFO     /     H2D   ·   PLA Basic   ·   0.4 mm',9,dim,True)
 text(518,817,f'{idx:02}  /  06',9,red,True)
def sub(x,y,topic):text(x,y,topic,14,ink,True)
def pic(name,x,y,w,h):
 P.insert_image((x,y,x+w,y+h),filename='render/'+name+'.png',keep_proportion=True)
def label(x,y,s):text(x,y,s,10,red,True)
def table(y,header,rows,cols,dh=26):
 box(34,y,527,dh,dark)
 for i,z in enumerate([header]+rows):
  if i>0 and i%2==1:box(34,y+i*dh,527,dh,bg)
  for x,t in zip(cols,z):
   end=text(x,y+dh*(i+.68),t,10 if i else 10.3,white if i==0 else ink,i==0 or x==cols[0])
   if x!=cols[-1] and end>cols[cols.index(x)+1]-4:print('too wide',t)
 return y+(1+len(rows))*dh
def init():
 global F
 F={}
 for style in ['Regular','Bold']:
  path='checks/'+style+'.otf'
  subprocess.run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSansCJK-'+style+'.ttc','--font-number=2','--retain-gids','--text-file=src/layout.py','--output-file='+path],check=True)
  F[style]=fitz.Font(fontfile=path)
init()

heading(1,'三环旋盖     /     装配总览','每个圆盘单独锁住，转开三个环盖就能取出')
pic('hero',31,103,533,356)
box(34,470,527,61,bg)
for x,title,desc in [(48,'232 × 149 mm','整机宽 × 桌面进深'),(186,'64°','面板与桌面夹角'),(301,'56.5–90 mm','中盘中心到底托'),(440,'0.64 mm','环盖内唇厚度')]:
 text(x,494,title,13,ink,True);text(x,516,desc,10,dim)
sub(34,563,'已有 V6 底座，只补打 05 号 Apple Watch 环盖')
row(34,588,'打开 print 目录中的 A25M8_V6.1_05_Watch.3mf。正面贴床，卡脚向上。打印参数见第 3 页。|等零件冷却，清理卡脚毛刺。断电后托住左侧小圆盘，将原盖逆时针旋至双线并取下。|保持小圆盘平放，按第 2 页装入新盖。现有面板、另外两个环盖和背面零件都可继续使用。',10.7,ink,20)
box(34,654,527,116,warm)
text(47,679,'首次制作，从第 5 页选择打印盘',12.5,ink,True)
row(47,702,'整套共 13 件，按第 4 页装好背面的支腿和中托，再按第 2 页放进充电器并锁上三个环盖。|左侧手表，中间 USB-C 朝下，右侧磁吸手机。两段软带旁的浮雕已与面板一体成型。|装上手表后检查表背与充电面的贴合。环盖靠卡脚挡肩承力，试装时检查是否自行回转。',10.35,ink,19)
heading(2,'05 – 07     /     正面快拆','圆点对双线放下，顺时针转到单线')
pic('section',30,105,535,302)
table(414,['从正面看','模型与识别','正面圆点锁定位置','转角','开孔直径'],[
 ['左侧手表','Watch · 小盖','正下方','20°','32.3 mm'],
 ['中间耳机','USB · 底部内侧有走线缺口','右上方，约 1 点钟','12°','56.7 mm'],
 ['右侧手机','Phone · 底部内侧完整','正下方','12°','56.7 mm']
],[44,133,292,421,475],24)
sub(34,539,'安装时先不放手机、手表或耳机盒')
row(34,562,'断电并拔线。先将中盘放平，软带自然舒展，再让两端落座。用手扶稳底座，按上表认准环盖。|盖面圆点对准面板上的一对短刻线中间，卡脚垂直插到底。正面看顺时针轻转到单线就停。|各盖向外轻提确认挡肩已扣住。两只大盖锁好后，上沿的平边要朝上。最后从下方插入电源线。',10.72,ink,18.8)
sub(34,647,'出门拆卸时，先取下所有设备')
row(34,672,'断电拔线，用手托住三个圆盘。逐个逆时针转回双线，垂直取走环盖，最后一起托起 UFO。|不要提拉软带。大盖转动时会经过镜头区域，务必先取走手机。背面四颗旋钮都不用动。',10.8,ink,19)
box(34,721,527,48,bg)
row(46,741,'两只大盖的卡脚位置不同，不能互换。盖子背面的小点数只用来区分位置，1 点为中盘、2 点为手机。|转不动先退回去。检查是否用错盖子、卡脚有毛边，或圆盘没有坐到底。',9.75,dim,16)
heading(3,'08 – 11   /   试配与切片','背面旋钮先试两个凹点的 M 号')
pic('test',34,111,222,199)
label(275,129,'选印 options 中的 00_Fit 试件')
row(275,155,'将试条的螺孔朝上，从侧面滑进短支架，|让长钩包住下边。旋钮从支架背面穿入。|逆时针轻退，感觉牙口落入后顺时针拧紧。|找到能徒手旋到底、贴紧后不摇的规格。',10.95,ink,19)
row(275,247,'把支架换成长槽试片，单独试滑动。松半圈|至一圈应能平滑移动，拧紧后手推不滑。|试件和正式件用同一卷料、同一喷嘴和参数。',10.45,dim,18)
table(328,['盖面标记','旋钮盘','单边设计间隙','怎么选'],[
 ['1 点','03_Rear_S','0.36 mm','M 发涩、拧不进时选，勿硬拧'],
 ['2 点','03_Rear_M','0.26 mm','推荐起点，试装两三次再判断'],
 ['3 点','03_Rear_L','0.16 mm','M 牙侧晃动明显，且 L 仍能徒手拧入时选']
],[45,122,228,333],25)
row(34,448,'间隙是螺纹名义半径差。拧到底后支腿仍摇，请先检查接触面是否有毛边或卡钩未到位。',10.35,dim)
sub(34,483,'Bambu Studio 起始设置')
table(502,['项目','建议值'],[
 ['机型与耗材','H2D 单喷嘴 0.4 mm，Bambu PLA Basic，温度跟随原厂耗材预设'],
 ['质量','统一 0.16 mm 层高，首层也用 0.16 mm，顶底各 5 层'],
 ['强度','4 道墙，面板和腿 20% 螺旋体填充。环盖、旋钮和滑托用 5 道墙、35% 填充'],
 ['速度','外墙 40 mm/s，内墙 80 mm/s，小轮廓 25 mm/s，首层 25 mm/s'],
 ['支撑与附着','按文件方向，关闭支撑。面板若翘边，仅给外圈加 5 mm 外沿'],
 ['配合补偿','保持 100% 比例，手动 XY 孔洞和轮廓补偿先归零。自动补偿状态保持一致']
],[45,136],26)
row(34,714,'3MF 只含毫米模型和摆放方向，导入为独立对象后自行切片。试装前让零件完全冷却。|检查流量校准、首层和接缝，去掉毛刺再试。PLA 不用主动加热腔体。|整套排盘时请先检查打印边界。需加外沿时单独打印面板，以免与相邻零件相碰。',10.5,dim,19)
heading(4,'01 – 04     /     背面装配','下钩承重，背面四颗长旋钮锁紧')
pic('back',32,102,530,366)
box(34,477,527,35,dark)
text(48,499,'外侧两颗固定支腿',11.2,white,True);text(223,499,'内侧两颗固定滑托',11.2,white,True);text(403,499,'杆长均为 14.6 mm',11.2,gold,True)
sub(34,546,'1   从两端套入支腿')
row(34,569,'先把充电器放在一旁。面板平背朝上，USB-C 宽槽朝下。支腿的大钩朝下，沿面板短边|分别从左右两端横向滑入。上端孔对正后，在两侧各拧一颗长旋钮。轻压两只脚使其落在|同一平面，再用手拧到贴合。不要硬掰上下卡边。',10.95,ink,18.7)
sub(34,645,'2   装上中托，先对到 80 mm')
row(34,668,'滑托横梁在上，两个挡唇绕到面板正面。两条长槽各穿入一颗长旋钮，留半圈便于滑动。|从背面看，最靠近挡唇的第一个小缺口对应 60 mm，每格 5 mm。把较大的 80 mm 缺口|对准面板下沿，保持左右齐平，再交替锁紧。长槽有效行程约 33.5 mm。',10.95,ink,18.7)
box(34,732,527,40,bg)
row(45,748,'下钩净厚 12.78 mm，面板边厚 12.40 mm。上下净跨 78.52 mm，板高 78 mm。|余量用于滑入，锁紧力由旋钮提供。若装好仍有晃动，检查脚是否坐平和螺纹是否滑牙。',9.75,dim,15)

heading(5,'打印清单     /     手表环盖','选择一份打印盘，避免重复打印')
table(116,['print 文件名后缀','内容与使用顺序'],[
 ['05_Watch','只换手表环盖，直接打印此文件。兼容 V6 面板'],
 ['13_All','整套 13 件，含两种中托。打印后会剩下一组备用托架'],
 ['11_Phone','手机托配置，零件 01–11。中间为机械支撑'],
 ['12_Earbuds','耳机托配置，跳过 04，用两只短托代替'],
 ['08_Spares','仅补打两只支腿、四颗长旋钮和两只耳机托']
],[44,191],25)
row(34,293,'分件 STL 编号见 docs/Map.png。首次制作可先打 options 中的 00A 和 00B，试座附带正式环盖。|先确认手机磁吸和插头空间，再打印整套。若保留试座的环盖，在整盘中删去重复的 05、06 和 07。',10.3,dim,18)
sub(34,355,'05 号手表环盖的配合变化')
table(373,['设计尺寸','V6','V6.1','作用'],[
 ['卡脚外侧单边间隙','0.345 mm','0.205 mm','减少径向晃动'],
 ['钩尖外侧单边间隙','0.37 mm','0.23 mm','增加挡肩下的搭接量'],
 ['装盘后轴向总余量','0.39 mm','0.12 mm','减少上下窜动'],
 ['开孔直径 / 唇厚','32.3 / 0.64 mm','32.3 / 0.64 mm','保留表背接触区域']
],[44,182,287,409],25)
sub(34,538,'断电试装，先确认转动顺畅')
row(34,561,'以上为模型名义尺寸。按手表盘厚 11.4 mm 估算，实际手感还受材料、层高、接缝和首层影响。|对准双线轻压到底，顺时针转到单线，轻提并试转三次。卡口没有弹簧自锁，不能保证消除回转。|若转不动、卡脚发白或表背不能贴合，请停止试装并换回原盖。',10.6,ink,18.8)
box(34,633,527,134,bg)
text(48,659,'安装后按使用姿势复核',12.6,ink,True)
row(48,683,'先在软垫上扶住手机试吸，逐步倾至 64°。检查取手机时充电盘不会跟着出来，环盖圆点不偏转。|伸缩托按带壳厚度约 13 mm 验证，两台手机并排时总宽建议小于 161 mm。镜头若顶住，上移|或调整中托，让手机能贴平。右侧靠磁吸，吸力不够时请停止竖放。|两条软带不能被环盖卡脚压住。任何部位需要用力掰或压时，先取出检查。',10.2,ink,18)
heading(6,'12 – 13     /     选配耳机托与实机检查','耳机盒用两只短托，保留中盘走线口')
pic('buds',34,110,262,172)
sub(310,131,'更换短托')
row(310,157,'先装好三个环盖，再卸下中间两颗长旋钮，|换成短托。两只短托从下方绕过面板下边，|复用原来的两颗长旋钮。托面距中盘中心|26 mm。要拆中间盖时若手指空间不足，|先把短托移开。',10.55,ink,19)
row(310,266,'耳机短托和手机伸缩托二选一。',9.7,dim)
sub(34,316,'直接压住硬壳外沿，连接带不承受固定力')
row(34,342,'两个大盖各有四个卡脚，手表盖有三个。卡口限制圆盘向前脱出，径向定位靠面板凹座。|按大盘外径 60 mm、小盘外径 36.5 mm、软带宽 24.8 mm、插头 12 × 7.1 mm 估算。|中盘为基准，手表中心在左 85.2–87.2 mm，手机中心在右 80.65–82.35 mm。|手表盖按 1° 步长检查 0–20° 行程，并在 0°、10° 和 20° 与整块面板核对。',10.8,ink,19)
box(34,428,527,76,warm)
text(47,450,'首次通电，请在旁观察',11.7,ink,True)
row(47,470,'若充电反复断开、明显升温、磁吸减弱、盖子回转或 PLA 变形，请立即停用。|新版手表盖尚未做实体打印、承载或通电验证。模型中的标称尺寸和留量需以实物试配为准。',10.4,ink,18)
sub(34,537,'三个位置的充电能力')
row(34,561,'Anker A25M8 手机位最高 15 W，Apple Watch 最高 5 W，中间 TWS 耳机位最高 5 W。|中间滑托可以承托手机，不能保证给第二台手机充电。右侧建议用兼容磁吸的手机壳。|首次测试请分别验证单个设备，再同时充电。厚壳、凸起镜头和环盖都会影响实际贴合。|本设计只改支撑与固定结构，不改原充电器电路。避免暴晒或在高温车内使用。',10.8,ink,18.8)
line(34,652,561,652)
label(34,678,'资料链接     /     点击打开')
links=[
 ('Anker  A25M8 产品页及兼容性问答','https://www.anker.com/products/a25m8-maggo-qi2-wireless-charging-station-magsafe-compatible'),
 ('A25M8  用户指南，第 2 页输出规格','https://fccid.io/2AOKB-A25M8/User-Manual/User-manual-7608749.pdf'),
 ('3D Printing Canada  H2D 运动精度与选配说明','https://3dprintingcanada.com/products/bambu-lab-h2d'),
 ('MatterHackers  H2D 光学校准资料','https://www.matterhackers.com/store/l/bambu-lab-h2d-3d-printer'),
 ('Dynamism  PLA Basic 的热变形及材料参数','https://www.dynamism.com/bambu-lab-pla-basic-black.html')]
for i,(s,url) in enumerate(links):
 x=34+276*(i%2);y=705+int(i/2)*25
 e=text(x,y,s,9.9,ink)
 line(x,y+3,e,y+3,red,.55)
 P.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(x,y-13,e,y+5),'uri':url})
D.set_metadata({'title':'A25M8 V6.1 试配与装配指南','author':'A25M8 / V6.1'})
D.set_toc([[1,name,i+1] for i,name in enumerate(['总览','环盖装卸','切片和背面螺纹','支腿和滑托','配合与排盘','实物检查与资料'])])
D.save('A25M8_V6.1_Guide.pdf',garbage=4,deflate=True)
D.close()
D=fitz.open('A25M8_V6.1_Guide.pdf')
for i,p in enumerate(D):
 print('page',i+1,len(p.get_text()),len(p.get_links()))
 p.get_pixmap(matrix=fitz.Matrix(.92,.92)).save('checks/page%d.png'%(i+1))
