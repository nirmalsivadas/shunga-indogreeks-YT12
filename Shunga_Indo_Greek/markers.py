# Map glyphs and encounter effects. All drawn geometry is original.
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageColor
from functools import lru_cache
def bgr(c):return ImageColor.getrgb(c)[::-1]
def clamp(a):return min(1,max(0,a))
def ease(z):z=clamp(z);return z*z*(3-2*z)
ink='#10272b';gold='#f8d490';cream='#fff3ce';copper='#a1391b';blue='#0b555f'
def pt(x,y):return (int(round(x)),int(round(y)))
def paste(im,art,x,y):
 x,y=pt(x-art.shape[1]/2,y-art.shape[0]/2)
 roi=im[max(y,0):y+art.shape[0],max(0,x):x+art.shape[1]]
 if not roi.size:return
 crop=art[max(0,-y):max(0,-y)+roi.shape[0],max(0,-x):max(0,-x)+roi.shape[1]]
 if roi.shape[:2]!=crop.shape[:2]:return
 a=crop[:,:,3:4].astype('f')*(1/255);roi[:]=roi+(crop[:,:,:3].astype('f')-roi)*a
def bgra(img):return cv2.cvtColor(np.asarray(img),cv2.COLOR_RGBA2BGRA)
@lru_cache(None)
def font(face,size):return ImageFont.truetype(('C:/Program Files/PostgreSQL/18/pgAdmin 4/web/pgadmin/static/fonts/OpenSans-Bold.ttf' if face=='segoeuib' and __import__('os').path.isfile('C:/Program Files/PostgreSQL/18/pgAdmin 4/web/pgadmin/static/fonts/OpenSans-Bold.ttf') else 'C:/Windows/Fonts/'+face+'.ttf'),size)
@lru_cache(400)
def label(txt,size=40,col=cream,face='georgiab',edge=ink,stroke=3,maxw=970):
 while font(face,size).getlength(txt)>maxw:size-=1
 ft=font(face,size);x,y,r,b=ft.getbbox(txt)
 pic=Image.new('RGBA',(r-x+stroke*2+10,b-y+stroke*2+10))
 d=ImageDraw.Draw(pic);d.text((stroke+5-x,stroke+5-y),txt,fill=col,font=ft,stroke_width=stroke,stroke_fill=edge)
 return bgra(pic)
def word(im,x,y,*args):paste(im,label(*args),x,y)
def ring(im,x,y,r,c,w=2):cv2.circle(im,pt(x,y),round(r),bgr(c),w,cv2.LINE_AA)
def line(im,a,b,c,w):cv2.line(im,pt(*a),pt(*b),bgr(c),w,cv2.LINE_AA)
def poly(im,ps,c):cv2.fillPoly(im,[np.int32(ps)],bgr(c),cv2.LINE_AA)
def pulse(im,x,y,t,c=cream,rad=54):
 f=t%1.65/1.65
 for r in (rad*(.33+.63*f),rad*(.19+.63*f)):
  ring(im,x,y,r,ink,4);ring(im,x,y,r,c,2)
@lru_cache(None)
def icon(kind,side=0,step=0,size=80,flip=False):
 pic=Image.new('RGBA',(144,144));d=ImageDraw.Draw(pic);c=[blue,'#8f3e17','#fff5cf'][side];a=cream if side!=2 else '#833a16'
 def p(xy,co=a):d.polygon(xy,co)
 def el(x,y,r,co=a):d.ellipse((x-r,y-r,x+r,y+r),co)
 def l(xy,w=5,co=a):d.line(xy,co,w,joint='curve')
 el(72,75,67,'#2d2016');el(72,72,66,gold);el(72,72,61,c);d.ellipse((16,16,128,128),outline=a,width=2)
 if kind in ['horse','rider']:
  p([(31,69),(47,59),(79,62),(95,41),(93,28),(103,37),(108,34),(119,60),(112,65),(102,56),(91,82),(54,88),(42,80)])
  l([(46,67),(31,75),(27,92)],5)
  for i,x in enumerate([49,56,82,90]):
   k=(1 if i%2 else -1)*(step-2);l([(x,79),(x+k*6,94),(x+k*9+4,109)],5)
  if kind=='rider':
   el(65,36,9);l([(64,46),(66,64),(78,75),(74,88)],8);l([(65,48),(82,60),(92,54)],4);l([(84,22),(80,73)],3)
  else:l([(63,62),(65,78),(77,77),(78,62)],5,'#c4933f')
 elif kind=='foot':
  for j,x in enumerate([46,72,98]):
   y=51-10*(j%2);el(x,y,8);l([(x,y+9),(x,y+32)],10)
   for k in [-1,1]:l([(x,y+30),(x+k*(7+step),y+49)],5)
   l([(x+12,y-21),(x+12,y+38)],3);p([(x+8,y-18),(x+12,y-30),(x+16,y-18)])
   el(x-3,y+21,13,c);el(x-3,y+21,11);el(x-3,y+21,6,c)
 elif kind=='elephant':
  d.rounded_rectangle((28,54,93,91),14,fill=a);el(95,61,19);el(87,61,12,c);el(87,61,10)
  for x in [41,54,75,85]:l([(x,82),(x+step-2,105)],9)
  l([(108,61),(110,91),(118,93),(121,84)],7);p([(100,73),(126,66),(104,79)])
  l([(39,52),(39,38),(74,38),(74,52)],5);el(59,31,6)
 elif kind=='stupa':
  d.pieslice((34,52,110,115),180,360,fill=a)
  for y,w in [(85,81),(96,94),(48,24),(38,33),(30,22)]:l([(72-w/2,y),(72+w/2,y)],6)
  l([(72,26),(72,58)],4)
 elif kind=='pillar':
  p([(43,38),(65,45),(72,32),(79,45),(101,38),(85,55),(59,55)]);l([(72,52),(72,106)],14)
  for y,w in [(60,30),(102,26),(111,47)]:l([(72-w/2,y),(72+w/2,y)],7)
 elif kind=='letter':
  d.rectangle((32,47,112,98),fill=a);l([(33,49),(72,75),(111,49)],5,c);el(72,75,8,'#b14125')
 elif kind=='royal':
  p([(27,50),(52,67),(72,35),(93,67),(117,50),(101,91),(43,91)]);l([(45,100),(99,100)],7)
  for x,y in [(29,47),(72,35),(115,47)]:el(x,y,5)
 elif kind=='seat':
  p([(33,42),(45,42),(45,55),(57,55),(57,42),(68,42),(68,55),(79,55),(79,42),(91,42),(91,55),(101,55),(101,42),(111,42),(111,104),(33,104)]);el(72,89,14,c);d.rectangle((58,89,86,105),fill=c)
 else:
  p([(72,29),(113,72),(72,114),(31,72)]);el(72,72,15,c)
 if flip:pic=pic.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 return bgra(pic.resize((size,size),Image.Resampling.LANCZOS))
def army(im,x,y,t,side=0,flip=False,scale=1):
 for j,(k,dx,dy,r) in enumerate([('foot',-53,29,57),('foot',-48,-24,59),('rider' if not side else 'elephant',6,0,79)]):
  st=int(12*t+j)%6;st=min(st,6-st)
  paste(im,icon(k,side,st,round(r*scale),flip),x+dx*scale*(-1 if flip else 1),y+(dy+3*math.sin(18*t+2*j))*scale)
def clash(im,x,y,u):
 if u<-.28 or u>1.8:return
 f=ease((u+.28)/.28);k=.75+.25*f+.16*math.exp(-max(0,u)*7)
 if 0<u<.65:
  for j in range(23):
   a=j*2.4;dist=(u**.67)*(115+80*math.sin(j*2.7)**2)
   def xy(z):return (x+z*math.cos(a),y+z*math.sin(a)+65*u*u)
   line(im,xy(dist),xy(dist+21*(1-u)),copper,6);line(im,xy(dist),xy(dist+21*(1-u)),cream,3)
  ring(im,x,y,25+u*135,gold,3)
 for sign in [-1,1]:
  a=sign*(.23+.56*f)
  def v(i,j):return (x+sign*(f-1)*77+k*(i*math.cos(a)-j*math.sin(a)),y+k*(i*math.sin(a)+j*math.cos(a)))
  for w,c in [(19,ink),(10,'#854324')]:line(im,v(0,19),v(0,65),c,w)
  for w,c in [(16,ink),(10,gold)]:line(im,v(-22,34),v(22,34),c,w)
  poly(im,[v(-12,27),v(-11,-50),v(0,-78),v(11,-50),v(12,27)],ink)
  poly(im,[v(-8,27),v(-7,-50),v(0,-70),v(7,-50),v(8,27)],'#fffbdf')
  poly(im,[v(0,27),v(0,-65),v(7,-48),v(8,27)],'#81a3ac')
 if 0<=u<.44:
  r=135;roi=im[int(y)-r:int(y)+r,int(x)-r:int(x)+r]
  if roi.shape[:2]==(270,270):
   yy,xx=np.ogrid[-r:r,-r:r];light=np.exp(-(xx*xx+yy*yy)/3100)*(1-u/.44)
   cv2.add(roi,np.uint8(light[:,:,None]*[100,200,250]),dst=roi)
def route(im,points,f,t,c=copper,ar=True):
 a=np.array(points);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))];d=u[-1]*clamp(f)
 def pos(at):return np.array([np.interp(at,u,x) for x in a.T])
 for j in np.arange(0,d-3,30 if ar else 20):
  start=pos(j);end=pos(min(j+(16 if ar else 9),d));line(im,start,end,cream if ar else ink,13 if ar else 11);line(im,start,end,c,8 if ar else 6)
 x,y=q=pos(d);v=q-pos(max(0,d-9));v/=max(.01,np.linalg.norm(v));h=np.array([-v[1],v[0]])
 if ar and d>10:
  for r,col in [(23,cream),(17,c)]:poly(im,[q+v*r,q-v*r*1.25+h*r,q-v*r*.66,q-v*r*1.25-h*r],col)
 return pos(max(0,d-58))

