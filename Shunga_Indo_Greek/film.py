from markers import *
from regions import towns,routes
from sequence import cuts,frames
from pathlib import Path
import bisect,csv,sys,subprocess,time,re,json
cv2.setNumThreads(4)
base='#091c1f';iv='#fff4d6';au='#ffda8b'
sans='segoeuib';serif='garabd';italic='georgiai'
hues=dict(zip('Mauryas Bactria Indo-Greeks Shungas Kanvas Sakas Indo-Parthians Yavanas'.split(),['#86885a','#5480bc','#11968c','#d05d3c','#579756','#ae5588','#93619f','#11968c']))
towns.update(Patala=(68.36,25.4,'town'))
def secs(v):
 h,m,s,ms=map(int,re.split('[:,]',v));return 3600*h+60*m+s+ms/1000
subs=[]
for block in Path('English.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'):
 n,ts,*lines=block.splitlines();a,b=map(secs,ts.split(' --> '))
 subs.append((a,b,lines))
assert len(subs)==81
def diamond(im,x,y,r,c):
 poly(im,[(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
def head(im,x,y,s,size=32):
 word(im,x,y,'\u200a'.join(s.upper()),size,au,sans,base,1,970)
def rule(im,y):
 for a,b in [(265,517),(563,815)]:line(im,(a,y),(b,y),'#c8ae73',2)
 diamond(im,540,y,8,au)
def opacity(im,orig,f):
 if f<1:cv2.addWeighted(im,f,orig,1-f,0,im)
def legend(im,names):
 widths=[font(sans,38).getlength(n) for n in names.split('|')]
 x=540-(sum(widths)+len(widths)*50+(len(widths)-1)*43)/2
 for n,w in zip(names.split('|'),widths):
  diamond(im,x+15,1360,16,iv);diamond(im,x+15,1360,13,hues[n])
  word(im,x+50+w/2,1360,n,38,iv,sans,base,2);x+=w+93
@lru_cache(4)
def src(i):
 p=Path('art/SHUNGA_%02d.png'%i) if i>0 else next(Path('plates').glob('%02d_*.jpg'%-i))
 im=cv2.imread(str(p));assert im is not None
 return im
flat=np.zeros((1920,1080,3),np.uint8);flat[:]=bgr(base)
@lru_cache(6)
def ramp(a,b,rev):
 t=np.linspace(0,1,b-a,dtype='f')[:,None];t=t*t*(3-2*t)
 w=np.repeat(t if rev else 1-t,1080,axis=1);return w,1-w
def fade(im,a,b,rev=False):cv2.blendLinear(im[a:b],flat[a:b],*ramp(a,b,rev),dst=im[a:b])
def art(im,i,u,top,amt):
 pic=src(i);h,w=pic.shape[:2];e=.48*u+.52*ease(u)
 v=e if amt>0 else 1-e
 sc=w/1080/(1+v*abs(amt))
 x=(w-1080*sc)*(.36 if i in (15,1,18,19) else .62 if i in (2,3,9,16) else .50)
 y=(top+v*abs(amt)*480)*w/1080
 cv2.warpAffine(pic,np.float32([[sc,0,x],[0,sc,y]]),(1080,1500),dst=im[:1500],flags=cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR)
 fade(im,860 if i==13 else 959,1500)
def reveal(old,new,f,x,y):
 if f<=0:return old
 if f>=1:return new
 yy,xx=np.ogrid[0:1500:5,0:1080:5]
 r=np.hypot(max(x,1080-x),max(y,1500-y))
 w=cv2.resize(np.clip((ease(f)*(r+180)-np.hypot(xx-x,yy-y))/180,0,1).astype('f'),(1080,1500))
 return cv2.blendLinear(old,new,1-w,w)
def river(im,t):
 # An abstract river course. No modern site is assigned to the episode.
 im[:1500]=cv2.warpAffine(src(-18),np.float32([[.61,0,3031],[0,.61,435]]),(1080,1500),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
 cv2.addWeighted(im[:1500],.3,np.full_like(im[:1500],bgr('#ead5ab')),.7,0,im[:1500])
 xs=np.arange(-5,1090,4)
 ys=710+90*np.sin(xs/158)+.17*(xs-540)
 for color,w in [('#6a8275',144),('#fee9ac',137),('#397c85',125),('#52919a',115)]:
  cv2.polylines(im,[np.int32(np.c_[xs,ys])],False,bgr(color),w,cv2.LINE_AA)
 for j in range(5):
  for k in range(-1,4):
   a=((t*43+j*123)%340)+k*340
   yy=ys-40+j*20+np.sin(xs/19+t)*2
   p=np.int32(np.c_[xs,yy])[(xs>a)&(xs<a+94)]
   if len(p)>1:cv2.polylines(im,[p],False,(181,184,137),2,cv2.LINE_AA)
 word(im,778,644,'Sindhu',43,iv,italic,ink,3)
 z=ease((t-72.5)/3.63)-ease((t-76.7)/3.4)
 x,y=194+270*z,432+303*z
 army(im,x,y,t,0,False,1.32);word(im,x,y-112,'Yavanas',42)
 q=ease((t-73.6)/2.6)-.63*ease((t-77)/3.5)
 x,y=842-264*q,1092-217*q
 army(im,x,y,t,1,True,1.25);word(im,x+88,y+139,'Vasumitra',42)
 paste(im,icon('horse',2,2,111),360+217*ease((t-77)/3.1),1065+62*ease((t-77)/3.1))
 if 75.94<t<78.02:
  tmp=im[:1500].copy();clash(im,518,806,t-76.22);opacity(im[:1500],tmp,ease((78.02-t)/.36)*ease((t-75.94)/.12))
def maps(im,j,u,t,d,num,cx,cy,w):
 if j==7:river(im,t);return
 z=.26*u+.74*ease(u);cx+=(z-.5)*w*.024;cy+=(z-.5)*w*.016;w/=1+.053*(z-.5)
 def xy(lon,lat):return 540+(lon-cx)*1080/w,780+(cy-lat)*1160/w
 def at(n):return xy(*towns[n][:2])
 a,b=96*w/1080,96*w/1160
 mat=np.float32([[a,0,(cx-53)*96-540*a],[0,b,(46-cy)*96-780*b]])
 def plate(n):return cv2.warpAffine(src(-n),mat,(1080,1500),flags=cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
 def shift(A,B,start,length,point):
  f=(t-start)/length
  if f<=0:return plate(A)
  if f>=1:return plate(B)
  return reveal(plate(A),plate(B),f,*at(point))
 if j==2:view=shift(1,2,14.32,2.3,'Pataliputra')
 elif j==3:view=shift(3,15,23.72,2.32,'Bactra')
 elif j==8:view=shift(4,5,85.85,2.35,'Sagala')
 elif j==12:view=shift(7,8,144.64,2.38,'Pataliputra')
 elif j==13:view=shift(8,9,150.42,2.25,'Kabul') if t<152.77 else shift(9,10,152.98,2.44,'Kandahar')
 else:view=plate(num)
 im[:1500]=view
 def travel(k,start,end,war=False):
  if t<start:return
  f=ease((t-start)/(end-start));pts=[xy(*p) for p in routes[k]]
  x,y=route(im,pts,f,t,'#b42718' if war else '#ffdb81',war)
  if war and f<.97:
   tmp=im[:1500].copy();army(im,x,y,t,0,False,.82);opacity(im[:1500],tmp,ease((.97-f)/.16))
  if not war:
   if f<.994:
    tmp=im[:1500].copy();paste(im,icon('rider',2,2,64),x,y);opacity(im[:1500],tmp,ease((.994-f)/.06))
   else:pulse(im,*pts[-1],t,iv)
 if j==3:travel('Passes',23.26,26.57,True)
 if j==5:
  travel('East',38.42,40.89,True);travel('South',41.53,44.18,True)
 if j==6:travel('Capital',46.63,50.37,True)
 if j==10:
  travel('Commerce',103.18,106.72);travel('Market',104,107.24)
 if j==11:travel('Embassy',122.7,126.22)
 names={1:'Taxila:R Vidisha:L Pataliputra:B',2:'Pataliputra:B Vidisha:L Saketa:T Mathura:L',3:'Bactra:L Kapisa:B Taxila:R',4:'Bactra:R Taxila:L Sagala:R Vidisha:L Pataliputra:B',5:'Sagala:R Saketa:R Madhyamika:B',6:'Mathura:T Saketa:T Pataliputra:B Vidisha:R',8:'Kabul:L Taxila:T Sagala:R Mathura:L',9:'Sagala:R Taxila:L',10:'Taxila:T Sagala:R Mathura:R Ujjain:T Vidisha:B',11:'Taxila:L Sagala:R Mathura:R Vidisha:L Besnagar:R',12:'Pataliputra:B Saketa:T Vidisha:R',13:'Kandahar:B Taxila:T Sagala:R',14:'Sagala:R Mathura:L Vidisha:L Pataliputra:B',15:'Bactra:L Kapisa:L Taxila:T Sagala:R Patala:L Mathura:L'}
 def zone(lon,lat,s,size=33):
  x,y=xy(lon,lat);word(im,x,y,'\u200a'.join(s.upper()),size,'#ffebbf',sans,ink,3)
 if j==1:zone(77.4,28,'Mauryas')
 if j==2:zone(85.3,28.25,'Magadha')
 if j==3:zone(70.6,31.59,'Gandhara');zone(72.22,37.65,'Hindu Kush',29)
 if j==4:zone(69.4,29,'Indo-Greeks');zone(81,26.65,'Shungas')
 if j==5:zone(81.8,24.05,'Shungas')
 if j==6:zone(84,24.12,'Magadha')
 if j==8:zone(71.1,30.05,'Indo-Greeks')
 if j==9:zone(73.6,30.48,'Punjab')
 if j==12:zone(85.1,26.93,'Magadha')
 if j==13:zone(70.2,28.75,'Indus valley',29)
 if j==14:zone(81,25.45,'Shungas');zone(78,20.88,'Vidarbha',27)
 if j==15:zone(68.35,29.55,'Indo-Greeks')
 for k,spec in enumerate(names[j].split()):
  name,orient=spec.split(':');x,y=at(name)
  f=ease((d-.12-k*.155)/.46)
  if not f:continue
  orig=im[:1500].copy() if f<1 else None
  if (j in [1,2,6,12] and name=='Pataliputra') or (j in [8,9] and name=='Sagala'):pulse(im,x,y,t,iv,51)
  royal=name=='Bactra' or (name=='Sagala' and j in (8,9,15)) or (name=='Pataliputra' and j!=6)
  if royal:paste(im,icon('royal',2,2,62),x,y)
  elif name=='Besnagar':paste(im,icon('pillar',2,2,65),x,y)
  elif not (name=='Vidisha' and j==11):
   ring(im,x,y,20,ink,-1);ring(im,x,y,16,au,-1);ring(im,x,y,8,ink,-1)
  txt=label(name,41,iv,'georgiab',ink,4)
  ex=txt.shape[1]/2+(39 if royal else 27)
  dx,dy={'L':(-ex,0),'R':(ex,0),'T':(0,-62),'B':(0,66)}[orient]
  if j==5 and name=='Saketa':dx=14;dy=-124
  if j==5 and name=='Madhyamika':dy+=65
  if j==11 and name in ('Vidisha','Besnagar'):dy=55 if name=='Vidisha' else -45
  tx=max(txt.shape[1]/2+40,min(1040-txt.shape[1]/2,x+dx))
  if abs(tx-x-dx)>22 and abs(dy)<25:dy=-69
  if abs(dy)>42:line(im,(x,y+np.sign(dy)*24),(tx,y+dy-np.sign(dy)*22),ink,3)
  paste(im,txt,tx,y+dy)
  if orig is not None:opacity(im[:1500],orig,f)
 if j==5:
  for name,when in [('Saketa',40.89),('Madhyamika',44.18)]:
   if t<when+1.43:
    tmp=im[:1500].copy();clash(im,*at(name),t-when);opacity(im[:1500],tmp,ease((when+1.43-t)/.32))
