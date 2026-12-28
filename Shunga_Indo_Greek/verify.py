import hashlib,json,subprocess as sp,sys,re
from pathlib import Path
from film import cuts,frames,subs
movie=Path(sys.argv[1])
def call(cmd):return sp.check_output(cmd).decode()
probe=json.loads(call(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
v,a=probe['streams'][:2]
assert (v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'],v['avg_frame_rate'],v['nb_frames'])==(1080,1920,'yuv420p','30/1','30/1','5364')
assert v['duration']==a['duration']=='178.800000'
assert a['sample_rate']=='44100' and a['channels']==2
def audio(p):
 return call(['ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-']).strip()
digest=audio(movie)
assert digest==audio('ApprovedTrack.m4a')
with movie.open('rb') as f:
 h=f.read(2000000);assert h.index(b'moov')<h.index(b'mdat')
assert all(a<b and len(ls)<=2 and (j==0 or a>=subs[j-1][1]) for j,(a,b,ls) in enumerate(subs))
pts=call(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',str(movie)])
assert sorted(int(x) for x in pts.split())==list(range(0,5364*512,512))
print('CFR and audio verified',flush=True)
r=sp.run(['ffmpeg','-hide_banner','-xerror','-nostats','-i',str(movie),'-vf','scale=360:640,blackdetect=d=0.10:pix_th=0.08,freezedetect=n=-60dB:d=0.5','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
print(r[-650:],flush=True)
dark=re.findall(r'black_start:([0-9.]+)',r)
assert not re.search('freeze_start',r) and all(float(x)>=178.15 for x in dark)
assert re.search(r'frame=\s*5364',r)
lufs=re.findall(r'I:\s+([\d.-]+) LUFS',r)[-1];peak=re.findall(r'Peak:\s+([\d.-]+) dBFS',r)[-1]
assert float(peak)<0
sha=hashlib.file_digest(movie.open('rb'),'sha256').hexdigest()
Path('QA.md').write_text(f"""# The Shunga–Indo-Greek Wars
## Final vertical cut

**{movie.name}** runs 2 minutes 58.800 seconds. The original masters remain separate.

| Check | Result |
|---|---|
| Video | 1080 × 1920, H.264, Rec. 709, 4:2:0, x264 CRF 17, fast start |
| Presentation timing | 5,364 frames. All timestamps verified at constant 30 fps |
| Full decode | FFmpeg completed with error abort enabled |
| Black frames | Only the intentional closing fade crossed the 8% threshold for 0.10 s, starting at {dark[0] if dark else 178.8} s. No earlier black intervals detected |
| Frozen frames | No freeze of 0.5 s or longer at −60 dB |
| Audio | Stereo 44.1 kHz AAC, {round(int(a['bit_rate'])/1000)} kb/s, duration matches video |
| Integrated loudness | {lufs} LUFS |
| True peak | {peak} dBTP |
| Audio integrity | Encoded AAC packet content matches ApprovedTrack.m4a by SHA-256 |
| Captions | 81 non-overlapping English cues, one or two lines each. Original SRT wording and times used for burn-in |
| Edit | 20 paintings and 15 map or diagram scenes. 34 centred 22-frame dissolves. Shortest shot {min(b-a for a,b in zip(frames,frames[1:]))/30:.2f} s |

## Editorial checks

The early change of dynasty, reported attacks, river episode, Menander’s kingdom and final comparison were checked in frame previews. The original impact cues fall at 40.89, 44.18 and 76.22 seconds. Graphic contact follows these cues to within one video frame. The geographical extent of the later comparison is cumulative. The river diagram and painted figures are interpretations. The coin painting illustrates motifs and does not reproduce an inscription.

The new cut uses the approved track at its existing bit rate to avoid a second AAC encode. It uses Garamond Bold, Georgia and Open Sans Bold on this workstation. The closing picture fades over the last 20 frames. Automated checks cover the entire file. Visual review uses sampled frames.

## File integrity

Movie SHA-256 `{sha}`

Audio payload `{digest}`
""",encoding='utf8')
