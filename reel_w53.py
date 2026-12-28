"""Build the week-of-Dec-28 Reels (silent 1080x1920 MP4) into img/. Run by render.py; skips existing files."""
import io, math, os, shutil, subprocess, sys, cairosvg
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from castkit import stick
def ffmpeg_bin():
    p=shutil.which('ffmpeg')
    if p: return p
    subprocess.run([sys.executable,'-m','pip','install','-q','imageio-ffmpeg'],check=True)
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
TEAL,ORANGE,INK,IVORY,PALE='#0E5E56','#F08A3C','#13201D','#F6F2EA','#CFE0DB'
W,H,FPS=1080,1920,30
def F(s,b=True): return ImageFont.truetype(os.path.join(HERE,'brand','bric700.ttf' if b else 'bric400.ttf'),s)
svg=open(os.path.join(HERE,'brand','kova-wordmark.svg')).read()
def wm(h,white=True):
    s=svg.replace('#13201D','#FFFFFF') if white else svg
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_height=h))).convert('RGBA')
WMW,WMD,WMBIG=wm(64),wm(64,False),wm(170)
def wrap(d,t,f,mw):
    out=[];l=''
    for w in t.split(' '):
        s=(l+' '+w).strip()
        if d.textlength(s,font=f)<=mw: l=s
        else: out.append(l); l=w
    out.append(l); return out
def ctext(d,t,f,y,fill,mw=920,lh=None):
    lh=lh or int(f.size*1.12)
    for l in wrap(d,t,f,mw):
        d.text(((W-d.textlength(l,font=f))/2,y),l,font=f,fill=fill); y+=lh
    return y
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def bgim(dark):
    im=Image.new('RGB',(W,H),TEAL if dark else IVORY)
    m=WMW if dark else WMD; im.paste(m,((W-m.width)//2,1650),m); return im
def hook(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    y=ctext(d,"Burnt yourself?",F(104),330,'#fff')
    if t>0.35: ctext(d,"Put down the toothpaste.",F(104),y+20,ORANGE)
    # burnt guy, hand up, shaking
    sh=6*math.sin(t*50)
    g=stick(d,330+sh,1560,1.25,'#fff',la=(-150,-20),ra=(40,10),mouth='o',face=0.6)
    hx,hy=g['hands'][0]
    for k in range(3):
        a=math.radians(-60+k*40); d.line((hx+40*math.cos(a),hy-40*math.sin(a)-10,hx+80*math.cos(a),hy-80*math.sin(a)-10),fill=ORANGE,width=10)
    # aunty with gele offering toothpaste
    reach=-55-25*ease(t*2.5)
    a=stick(d,770,1560,1.25,'#fff',la=(25,10),ra=(180+reach+180,0) if False else (-reach-180,0),mouth='smile',gele=ORANGE,face=-0.6)
    tx,ty=a['hands'][1] if a['hands'][1][0]<a['hands'][0][0] else a['hands'][0]
    d.rounded_rectangle((tx-95,ty-22,tx+10,ty+22),radius=12,fill='#fff'); d.rectangle((tx-120,ty-12,tx-95,ty+12),fill=PALE)
    d.rectangle((tx-75,ty-8,tx-15,ty+8),fill=ORANGE)
    return im
def myth(word,dark):
    def fn(t):
        im=bgim(dark); d=ImageDraw.Draw(im); fg='#fff' if dark else INK
        ctext(d,"Myth",F(54,False),560,PALE if dark else '#4E5B57')
        f=F(170); ctext(d,word,f,700,fg,mw=1000)
        if t>0.25: d.line((90,800,90+ (W-180)*ease((t-0.25)*5),800),fill=ORANGE,width=16)
        # stamp X
        p=ease((t-0.25)*5)
        if t>0.25:
            s=(1.7-0.7*p)*0.62; L=Image.new('RGBA',(520,520),(0,0,0,0)); dl=ImageDraw.Draw(L)
            dl.line((80,80,440,440),fill=ORANGE,width=70); dl.line((440,80,80,440),fill=ORANGE,width=70)
            L=L.rotate(-8*p,resample=Image.BICUBIC).resize((int(520*s),int(520*s)))
            L.putalpha(L.getchannel('A').point(lambda v:int(v*min(1,p*1.5)*0.92)))
            sh=int(10*math.sin(t*60)*(1-p)) if p<1 else 0
            im.paste(L,(330-L.width//2+sh,1250-L.height//2),L)
        stick(d,760+int(14*math.sin(t*30)) if t>0.3 else 760,1560,1.05,fg,la=(-75,-105),ra=(75,105),mouth='frown',face=math.sin(t*30) if t>0.3 else 0)
        return im
    return fn
def instead(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    ctext(d,"Do this instead",F(120),520,'#fff')
    up=145+8*math.sin(t*20)
    stick(d,540,1560,1.3,'#fff',la=(-35,-10),ra=(up,10),mouth='smile')
    return im
def water(t):
    im=bgim(False); d=ImageDraw.Draw(im)
    ctext(d,"Cool it under clean running water",F(84),330,INK)
    d.rounded_rectangle((420,640,760,710),radius=30,fill=TEAL); d.rounded_rectangle((680,640,760,800),radius=30,fill=TEAL)
    for i in range(6):
        y=815+((i*60+t*600)%330); d.rounded_rectangle((702,y,738,y+44),radius=18,fill='#7FB7AE')
    stick(d,590,1560,1.2,INK,la=(-25,-10),ra=(100,-5),mouth='smile',face=0.5)
    cx,cy,r=830,1400,115
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=PALE,width=18)
    d.arc((cx-r,cy-r,cx+r,cy+r),-90,-90+360*ease(t*1.2),fill=ORANGE,width=18)
    n=min(20,int(20*ease(t*1.2))); s_=f"{n} min"; f=F(66)
    d.text((cx-d.textlength(s_,font=f)/2,cy-42),s_,font=f,fill=INK)
    return im
def hospital(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    y=ctext(d,"Large or deep burn?",F(96),300,'#fff')
    if t>0.2: y=ctext(d,"Face or hands?",F(96),y+10,'#fff')
    if t>0.45:
        d.rounded_rectangle((110,y+50,970,y+210),radius=80,fill=ORANGE)
        f=F(74); s_="Go to the hospital"; d.text(((W-d.textlength(s_,font=f))/2,y+85),s_,font=f,fill='#fff')
    # hospital building
    d.rectangle((640,1150,960,1560),fill=IVORY); d.polygon([(620,1160),(800,1050),(980,1160)],fill=IVORY)
    d.rectangle((780,1180,820,1300),fill=ORANGE); d.rectangle((740,1220,860,1260),fill=ORANGE)
    d.rectangle((770,1440,830,1560),fill=TEAL)
    x=180+300*ease(t*1.1)
    stick(d,x,1560,1.05,'#fff',la=(30,-20),ra=(-30,-20),mouth='flat',face=0.6,walk=t*25)
    return im
def save(t):
    im=bgim(False); d=ImageDraw.Draw(im)
    ctext(d,"Save this for crossover night",F(104),330,INK)
    ctext(d,"Send it to the person cooking the jollof",F(52,False),640,'#4E5B57')
    g=stick(d,380,1560,1.2,INK,la=(25,10),ra=(-120,-40),mouth='smile',face=0.4)
    px,py=g['hands'][1]; d.rounded_rectangle((px-20,py-110,px+50,py+10),radius=12,fill=TEAL)
    # cook with pot
    c=stick(d,760,1560,1.2,INK,la=(-35,-50),ra=(35,50),mouth='smile',face=-0.4,gele=ORANGE)
    py2=int(sum(h[1] for h in c['hands'])/2)
    d.rounded_rectangle((650,py2-10,870,py2+80),radius=20,fill=ORANGE)
    for k,xx in enumerate((700,760,820)):
        d.line([(xx+10*math.sin(j/2+t*8+k),py2-20-j*8) for j in range(6)],fill='#9BB',width=8)
    return im
def end(t):
    im=Image.new('RGB',(W,H),TEAL); d=ImageDraw.Draw(im)
    im.paste(WMBIG,((W-WMBIG.width)//2,560),WMBIG)
    def c(s,f,y,col): d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=col)
    c("Free health guidance",F(70),820,'#fff'); c("on WhatsApp",F(70),900,'#fff')
    c("English & Pidgin",F(46,False),1010,PALE)
    d.rounded_rectangle((240,1110,840,1220),radius=55,fill='#fff'); c("Link in bio",F(48),1135,TEAL)
    c("+234 810 429 4505",F(44,False),1270,'#fff')
    c("Kova is not a doctor. Emergency? Call 112.",F(34,False),1500,PALE)
    return im

# ---------- Friday: POV more than a hangover
def lying(d_im,x,y,col,s=1.0):
    d=ImageDraw.Draw(d_im); w=int(12*s); hr=44*s
    hx=x-200*s; d.ellipse((hx-hr,y-hr,hx+hr,y+hr),outline=col,width=w)
    for dx in (-hr*0.35,hr*0.35): d.arc((hx+dx-10*s,y-hr*0.35,hx+dx+10*s,y-hr*0.05),0,180,fill=col,width=max(3,int(5*s)))
    d.line((hx-hr*0.3,y+hr*0.4,hx+hr*0.3,y+hr*0.4),fill=col,width=max(3,int(5*s)))
    nx=hx+hr+4*s; hip=x+110*s
    d.line((nx,y,hip,y),fill=col,width=w)
    d.line([(nx+30*s,y),(nx+90*s,y-50*s),(nx+150*s,y-20*s)],fill=col,width=w,joint='curve')
    d.line([(nx+30*s,y),(nx+80*s,y+40*s),(nx+140*s,y+50*s)],fill=col,width=w,joint='curve')
    d.line([(hip,y),(hip+80*s,y-30*s),(hip+160*s,y-10*s)],fill=col,width=w,joint='curve')
    d.line([(hip,y),(hip+90*s,y+10*s),(hip+170*s,y+20*s)],fill=col,width=w,joint='curve')
def sofa(d,x,y,col):
    d.rounded_rectangle((x,y,x+640,y+150),radius=40,fill=col)
    d.rounded_rectangle((x-40,y-60,x+60,y+190),radius=40,fill=col); d.rounded_rectangle((x+580,y-60,x+680,y+190),radius=40,fill=col)
def h_hook(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    y=ctext(d,"POV: crossover don finish",F(96),300,'#fff')
    if t>0.3: ctext(d,"and your guy no gree wake up",F(96),y+10,ORANGE)
    sofa(d,170,1330,'#0A4741')
    lying(im,520,1300,'#fff',1.0)
    sh=int(14*math.sin(t*40))
    stick(d,860+sh,1560,1.0,'#fff',la=(-70,-40),ra=(30,10),mouth='o',hair='#fff',face=-0.6)
    f=F(80)
    for k in range(3):
        p=(t*1.4+k*0.33)%1; d.text((420+k*70+p*30,1080-k*70-p*50),'z',font=F(56+k*18),fill=PALE)
    return im
def h_question(t):
    im=bgim(False); d=ImageDraw.Draw(im)
    ctext(d,"Is it just a hangover?",F(110),420,INK)
    stick(d,480,1560,1.3,INK,la=(-35,-15),ra=(35,15),mouth='flat',hair=INK,face=0.4)
    s=1+0.06*math.sin(t*12)
    r=int(70*s); d.rounded_rectangle((640,820,640+2*r+40,820+2*r),radius=30,fill=ORANGE)
    f=F(120); d.text((640+r+20-d.textlength('?',font=f)/2,820+r-80),'?',font=f,fill='#fff')
    return im
SIGNS=["Confusion","Vomiting that won't stop","Slow or irregular breathing","Can't be woken"]
def h_signs(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    ctext(d,"It's more than a hangover if:",F(84),300,'#fff')
    y=520; f=F(70); n=len(SIGNS)
    for i,s_ in enumerate(SIGNS):
        p=ease(t*(n+0.8)-i)
        if p<=0: break
        d.ellipse((110,y+20,150,y+60),fill=ORANGE)
        for l in wrap(d,s_,f,780):
            d.text((190-int((1-p)*40),y),l,font=f,fill='#fff'); y+=84
        y+=46
    lying(im,560,1420,PALE,0.8)
    return im
def h_call(t):
    im=bgim(False); d=ImageDraw.Draw(im)
    ctext(d,"Call 112 or go to the hospital",F(100),330,INK)
    g=stick(d,380,1560,1.3,INK,la=(-30,-10),ra=(145,-15),mouth='flat',hair=INK,face=0.5)
    hx,hy=g['hands'][1]; d.rounded_rectangle((hx-24,hy-110,hx+44,hy+10),radius=12,fill=TEAL)
    s=1+0.05*math.sin(t*14); r=int(130*s); cx,cy=800,900
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=ORANGE)
    f=F(120); d.text((cx-d.textlength('112',font=f)/2,cy-75),'112',font=f,fill='#fff')
    return im
def h_save(t):
    im=bgim(True); d=ImageDraw.Draw(im)
    ctext(d,"Save this. Send it to your crossover crew.",F(96),330,'#fff')
    for x,kw in [(260,dict(hair='#fff')),(540,dict()),(820,dict(cap=ORANGE))]:
        stick(d,x,1560,0.95,'#fff',la=(-150,-10),ra=(150,10),mouth='smile',**kw)
    return im
def build(beats,out):
    if os.path.exists(out): return
    ff=subprocess.Popen([ffmpeg_bin(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for fn,sec in beats:
        n=int(sec*FPS)
        for i in range(n): ff.stdin.write(fn(i/n).tobytes())
    ff.stdin.close(); ff.wait(); print('rendered',out)
IMG=os.path.join(HERE,'img')
build([(hook,2.2),(myth("Butter?",False),1.1),(myth("Oil?",True),1.1),(myth("Toothpaste?",False),1.3),
       (instead,1.1),(water,3.4),(hospital,2.8),(save,1.8),(end,2.6)], os.path.join(IMG,'w53-reel-mon-burns-myth.mp4'))
build([(h_hook,2.8),(h_question,1.6),(h_signs,4.6),(h_call,2.8),(h_save,2.0),(end,2.6)], os.path.join(IMG,'w53-reel-fri-more-than-hangover.mp4'))
