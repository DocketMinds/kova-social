import math
from PIL import ImageDraw
def pt(x,y,a,l): return (x+l*math.sin(math.radians(a)), y+l*math.cos(math.radians(a)))
def stick(d,x,feet,s=1.0,col='#13201D',la=(30,20),ra=(-30,-20),legs=(15,-15),mouth='smile',gele=None,lean=0,face=0,walk=None,hair=None,cap=None):
    """la/ra: (shoulder angle, elbow extra) degrees from straight down; positive = to the figure's right (screen right)."""
    w=int(12*s); leg=135*s; body=160*s; hr=46*s; arm=70*s
    hip=(x,feet-leg*0.97)
    if walk is not None:
        legs=(25*math.sin(walk),-25*math.sin(walk))
    for a in legs:
        k=pt(*hip,a,leg*0.55); f=pt(*k,a*0.6,leg*0.5)
        d.line([hip,k,f],fill=col,width=w,joint='curve')
    neck=pt(*hip,180+lean,body)
    d.line([hip,neck],fill=col,width=w)
    sh=pt(*hip,180+lean,body*0.82)
    hands=[]
    for (a,e) in (la,ra):
        el=pt(*sh,a,arm); hd=pt(*el,a+e,arm)
        d.line([sh,el,hd],fill=col,width=w,joint='curve'); hands.append(hd)
    hc=pt(*neck,180+lean,hr+4*s)
    d.ellipse((hc[0]-hr,hc[1]-hr,hc[0]+hr,hc[1]+hr),outline=col,width=w)
    if gele:
        d.pieslice((hc[0]-hr*1.35,hc[1]-hr*1.75,hc[0]+hr*1.35,hc[1]+hr*0.2),180,360,fill=gele)
        d.ellipse((hc[0]+hr*0.6,hc[1]-hr*1.5,hc[0]+hr*1.4,hc[1]-hr*0.7),fill=gele)
    if hair:
        d.ellipse((hc[0]-hr*0.75,hc[1]-hr*1.75,hc[0]+hr*0.75,hc[1]-hr*0.45),fill=hair)
    if cap:
        d.chord((hc[0]-hr*1.05,hc[1]-hr*1.25,hc[0]+hr*1.05,hc[1]+hr*0.6),180,360,fill=cap)
        d.rectangle((hc[0],hc[1]-hr*0.38,hc[0]+hr*1.6,hc[1]-hr*0.2),fill=cap)
    ex=hc[0]+face*hr*0.25; ey=hc[1]-hr*0.1; er=5*s
    for dx in (-hr*0.35,hr*0.35):
        d.ellipse((ex+dx-er,ey-er,ex+dx+er,ey+er),fill=col)
    my=hc[1]+hr*0.38; mw=hr*0.4
    if mouth=='smile': d.arc((ex-mw,my-mw*0.9,ex+mw,my+mw*0.5),20,160,fill=col,width=max(3,int(6*s)))
    elif mouth=='frown': d.arc((ex-mw,my-mw*0.1,ex+mw,my+mw*1.1),200,340,fill=col,width=max(3,int(6*s)))
    elif mouth=='o': d.ellipse((ex-mw*0.4,my-mw*0.3,ex+mw*0.4,my+mw*0.5),outline=col,width=max(3,int(6*s)))
    elif mouth=='flat': d.line((ex-mw*0.6,my+mw*0.1,ex+mw*0.6,my+mw*0.1),fill=col,width=max(3,int(6*s)))
    return {'hands':hands,'head':hc,'hr':hr}

import io, math, random, cairosvg, sys
from PIL import Image, ImageDraw, ImageFont

TEAL,ORANGE,INK,IVORY,MUTE,PALE='#0E5E56','#F08A3C','#13201D','#F6F2EA','#4E5B57','#CFE0DB'
import os
HERE=os.path.dirname(os.path.abspath(__file__))
B=os.path.join(HERE,'brand')+'/'
def F(s,b=True): return ImageFont.truetype(B+('bric700.ttf' if b else 'bric400.ttf'),s)
svg=open(B+'kova-wordmark.svg').read()
def wm(h,white):
    x=svg.replace('#13201D','#FFFFFF') if white else svg
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=x.encode(),output_height=h))).convert('RGBA')
def wrap(d,t,f,mw):
    out=[]
    for para in t.split('\n'):
        l=''
        for w in para.split(' '):
            s=(l+' '+w).strip()
            if d.textlength(s,font=f)<=mw: l=s
            else: out.append(l); l=w
        out.append(l)
    return out
def block(d,x,y,t,f,fill,mw,lh):
    for l in wrap(d,t,f,mw): d.text((x,y),l,font=f,fill=fill); y+=lh
    return y
# ---- props
def phone(d,x,y,col=TEAL,s=1):
    d.rounded_rectangle((x-18*s,y-70*s,x+30*s,y+10*s),radius=10,fill=col)
def bubble(d,x,y,w,h,txt,f,fill,tc):
    d.rounded_rectangle((x,y,x+w,y+h),radius=30,fill=fill)
    d.polygon([(x+40,y+h-2),(x+70,y+h-2),(x+30,y+h+34)],fill=fill)
    d.text((x+(w-d.textlength(txt,font=f))/2,y+(h-f.size)/2-6),txt,font=f,fill=tc)
def fireworks(d,cx,cy,r,col):
    for i in range(12):
        a=i*math.pi/6
        d.line((cx+r*0.35*math.cos(a),cy+r*0.35*math.sin(a),cx+r*math.cos(a),cy+r*math.sin(a)),fill=col,width=10)
def confetti(d,box,seed=3):
    rnd=random.Random(seed); x0,y0,x1,y1=box
    for _ in range(40):
        x=rnd.randint(x0,x1); y=rnd.randint(y0,y1); c=rnd.choice([ORANGE,PALE,'#F3C56B'])
        d.rectangle((x,y,x+14,y+24),fill=c)
def clinic(d,x,y,s,col,cross=ORANGE,door=TEAL):
    d.rectangle((x,y,x+260*s,y+300*s),fill=col); d.polygon([(x-20*s,y+10*s),(x+130*s,y-90*s),(x+280*s,y+10*s)],fill=col)
    cx=x+130*s; d.rectangle((cx-18*s,y+30*s,cx+18*s,y+130*s),fill=cross); d.rectangle((cx-50*s,y+62*s,cx+50*s,y+98*s),fill=cross)
    d.rectangle((cx-30*s,y+190*s,cx+30*s,y+300*s),fill=door)
def car(d,x,y,col):
    d.rounded_rectangle((x,y+60,x+330,y+170),radius=40,fill=col); d.rounded_rectangle((x+60,y,x+260,y+100),radius=40,fill=col)
    for wx in (x+70,x+260): d.ellipse((wx-38,y+140,wx+38,y+216),fill=INK); d.ellipse((wx-14,y+164,wx+14,y+192),fill=PALE)
def tap(d,x,y,col):
    d.rounded_rectangle((x-260,y,x+40,y+60),radius=28,fill=col); d.rounded_rectangle((x-30,y,x+40,y+140),radius=28,fill=col)
    for i in range(5): d.rounded_rectangle((x-12,y+160+i*58,x+22,y+200+i*58),radius=16,fill='#7FB7AE')
def pot(d,x,y,col,steam='#9BB'):
    d.rounded_rectangle((x,y,x+220,y+120),radius=24,fill=col); d.rectangle((x-14,y-10,x+234,y+16),fill=col)
    for k,xx in enumerate((x+50,x+110,x+170)):
        d.line([(xx+10*math.sin(j/2+k),y-24-j*12) for j in range(7)],fill=steam,width=8)
# ---- canvas
def canvas(kind,theme):
    dark=theme=='teal'; W,H=(1080,1350) if kind=='post' else (1080,1920)
    im=Image.new('RGB',(W,H),TEAL if dark else IVORY); m=wm(96 if kind=='post' else 120,dark)
    im.paste(m,(84,80) if kind=='post' else (72,230),m)
    return im,ImageDraw.Draw(im),dark
def text(d,dark,y,eyebrow=None,title=None,body=None,bullets=(),ts=96,bs=52,ew=888):
    fg='#fff' if dark else INK
    if eyebrow: y=block(d,96,y,eyebrow,F(44),ORANGE if dark else '#B5531A',ew,56)+14
    if title: y=block(d,96,y,title,F(ts),fg,888,int(ts*1.1))+30
    if body: y=block(d,96,y,body,F(bs,False),fg,880,int(bs*1.35))+18
    for b in bullets:
        d.ellipse((96,y+18,118,y+40),fill=ORANGE); y=block(d,140,y,b,F(bs-4,False),fg,840,int(bs*1.3))+16
    return y
def footer(d,dark,kind,t="Kova is not a doctor. In an emergency, go to the nearest hospital or call 112."):
    block(d,96,1220 if kind=='post' else 1560,t,F(32 if kind=='post' else 34,False),PALE if dark else MUTE,888,44)
FEET=1490
