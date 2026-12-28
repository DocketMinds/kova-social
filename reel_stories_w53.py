"""Turn the w53 cast story PNGs into ~12 s story videos: lines appear one by one, then the scene.
Run by render.py; reads img/<name>.png, writes img/<name>-vid.mp4, skips existing files."""
import os, shutil, subprocess, sys
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); IMG=os.path.join(HERE,'img')
FPS=30
# name -> y where the text ends and the scene starts
STORIES={'w53c-story-mon-breast-changes':973,'w53c-story-tue-skin-rash':938,'w53c-story-wed-crowd-numbers':1015,'w53c-story-thu-no-drink-drive':763,
 'w53c-story-fri-new-year':938,'w53c-story-sat-faq-right-care':959,'w53c-story-sun-back-to-work':938,
 'w53c-story-wed-crossover-answer':973,'w53c-story-fri-burns-answer-v2':903}
def ffmpeg_bin():
    p=shutil.which('ffmpeg')
    if p: return p
    subprocess.run([sys.executable,'-m','pip','install','-q','imageio-ffmpeg'],check=True)
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
def bands(im,bg,y0,y1):
    px=im.load(); W=im.width; rows=[]
    for y in range(y0,y1):
        rows.append(any(px[x,y]!=bg for x in range(0,W,3)))
    out=[];start=None;gap=0
    for i,r in enumerate(rows):
        if r:
            if start is None: start=i
            gap=0
        elif start is not None:
            gap+=1
            if gap>14: out.append((y0+start,y0+i-gap+1)); start=None; gap=0
    if start is not None: out.append((y0+start,y1))
    return out
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def build(name,yend):
    src=os.path.join(IMG,name+'.png'); out=os.path.join(IMG,name+'-vid.mp4')
    if os.path.exists(out) or not os.path.exists(src): return
    full=Image.open(src).convert('RGB'); W,H=full.size; bg=full.getpixel((5,5))
    base=Image.new('RGB',(W,H),bg)
    base.paste(full.crop((0,0,W,380)),(0,0)); base.paste(full.crop((0,1540,W,H)),(0,1540))
    lines=bands(full,bg,380,yend)
    scene=full.crop((0,yend,W,1540))
    t_lines=[0.4+i*0.5 for i in range(len(lines))]
    t_scene=(t_lines[-1] if t_lines else 0.4)+0.6
    dur=max(11.0,t_scene+8.0)
    ff=subprocess.Popen([ffmpeg_bin(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for f in range(int(dur*FPS)):
        t=f/FPS; fr=base.copy()
        for (a,b),ts in zip(lines,t_lines):
            p=ease((t-ts)/0.4)
            if p<=0: continue
            crop=full.crop((0,a,W,b)); dy=int((1-p)*24)
            if p<1:
                under=fr.crop((0,a+dy,W,b+dy)); crop=Image.blend(under,crop,p)
            fr.paste(crop,(0,a+dy))
        p=ease((t-t_scene)/0.6)
        if p>0:
            s=0.94+0.06*p; sc=scene.resize((int(W*s),int(scene.height*s)))
            x=(W-sc.width)//2; y=yend+(scene.height-sc.height)
            under=fr.crop((x,y,x+sc.width,y+sc.height)); fr.paste(Image.blend(under,sc,p),(x,y))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait(); print('rendered',out)
for n,y in STORIES.items(): build(n,y)
