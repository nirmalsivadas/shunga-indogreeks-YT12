from film import *
def view(n,F):
 start,end=frames[n:n+2];_,i,tag,title,*args=cuts[n];d=(F-start)/30;t=F/30
 u=clamp((F-start+11)/(end-start+22));im=flat.copy()
 if i>0:art(im,i,u,*args)
 else:
  maps(im,-i,u,t,d,*args[:4]);im[:85]=flat[:85];fade(im,85,369,True);fade(im,1160,1460);im[1460:1500]=flat[1460:1500]
 alpha=ease(min((F-start) if start else 13,(end-F) if end<5364 else 13)/13)
 if alpha==0:return im
 orig=im[:1500].copy() if alpha<1 else None
 if i==13:
  head(im,540,1105,tag,34);word(im,540,1213,title,106,iv,serif,base,1,1002)
  rule(im,1300);word(im,540,1385,'The Struggle for Northern India',57,iv,italic,base,1,958)
 elif i>0:
  head(im,540,1292,tag);word(im,540,1392,title,84,iv,serif,base,1,990)
 else:
  head(im,540,80,tag,34);word(im,540,165,title,82,iv,serif,base,1,977);rule(im,240)
  names,note=args[4:]
  switch={-2:[(14.44,'Mauryas','Shungas')],-3:[(23.91,'Bactria',names)],-12:[(144.98,'Shungas','Kanvas')],-13:[(150.96,'Indo-Greeks','Sakas|Indo-Greeks'),(153.42,'Sakas|Indo-Greeks','Indo-Parthians')]}
  if i in switch:
   cut,old,new=min(switch[i],key=lambda c:abs(c[0]-t));names=old if t<cut else new
   under=im[1315:1400].copy();legend(im,names);opacity(im[1315:1400],under,ease(abs(t-cut)/.34))
  else:legend(im,names)
  word(im,540,1432,note,38,au,italic,base,1,935)
 line(im,(91,1490),(989,1490),'#455047',2)
 if orig is not None:opacity(im[:1500],orig,alpha)
 return im
def frame(F):
 n=bisect.bisect_right(frames,F)-1
 k=n if F-frames[n]<11 else n+1
 if 0<k<len(cuts) and abs(F-frames[k])<=11:
  z=ease((F-frames[k]+11)/22);im=cv2.addWeighted(view(k-1,F),1-z,view(k,F),z,0)
 else:im=view(n,F)
 for a,b,ls in subs:
  if a<=F/30<b:
   for j,s in enumerate(ls):word(im,511,1593+(j-(len(ls)-1)/2)*71,s,52,'#fffaf1',sans,'#050f11',3,911)
   break
 x=91+898*F/5363
 line(im,(91,1740),(989,1740),'#556668',3);line(im,(91,1740),(x,1740),au,3);diamond(im,x,1740,9,au)
 if F>5344:cv2.convertScaleAbs(im,dst=im,alpha=ease((5364-F)/20))
 return im
def sheet():
 grid=[]
 for k in range(len(cuts)):
  a,b=frames[k:k+2]
  grid.append(cv2.resize(frame(int(.37*a+.63*b)),(216,384),interpolation=cv2.INTER_AREA))
 cv2.imwrite('Scenes.jpg',np.vstack([np.hstack(grid[j:j+5]) for j in range(0,35,5)]),[1,94])
 cues=json.loads(Path('mix.json').read_text())['cues']
 with open('Scene-timing.csv','w',encoding='utf-8-sig',newline='') as stream:
  out=csv.writer(stream);out.writerow(['Scene','Cut frame inclusive','End frame exclusive','Time in','Time out','Visual','Heading','Action','Camera','Crossfade in frames','Cue numbers','Narration overlapping shot','Sound cues beginning in shot'])
  for n,s in enumerate(cuts):
   a,b=frames[n:n+2];i=s[1];cover=[(j+1,' '.join(ls)) for j,(x,y,ls) in enumerate(subs) if y>a/30 and x<b/30]
   out.writerow([n+1,a,b,round(a/30,3),round(b/30,3),'SHUNGA_%02d.png'%i if i>0 else 'Map %02d'%-i,s[3],s[2] if i>0 else s[-1],('Push' if s[5]>0 else 'Pull') if i>0 else ('River schematic' if i==-7 else 'Map push and drift'),22 if a else 0,','.join(str(j) for j,_ in cover),' '.join(l for _,l in cover),' / '.join(str(c['at'])+' '+c['sound'] for c in cues if a<=c['at']*30<b)])
def render(filename):
 args=['ffmpeg','-hide_banner','-loglevel','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-framerate','30','-i','-','-i','ApprovedTrack.m4a','-map','0:v','-map','1:a','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-g','60','-c:a','copy','-movflags','+faststart','-metadata','title=The Shunga–Indo-Greek Wars',filename]
 p=subprocess.Popen(args,stdin=subprocess.PIPE);start=time.time()
 for f in range(5364):
  p.stdin.write(memoryview(frame(f)))
  if f%180==0: print(f,round(time.time()-start,2),flush=True)
 p.stdin.close();assert not p.wait()
if __name__=='__main__':
 if len(sys.argv)==1:sheet()
 else:render(sys.argv[1])
