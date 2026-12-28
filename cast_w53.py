from castkit import *
import os
out={}
def save(name,im,yend=None,foot=True):
    if foot and 'poll' not in name:
        dd=ImageDraw.Draw(im); kind='post' if 'post' in name else 'story'
        footer(dd,im.getpixel((5,1300))[0]<100,kind)
    p=os.path.join(HERE,'img',name+'.png')
    if not os.path.exists(p): im.save(p,optimize=True); print('rendered',p); out[name]=yend
S=0.95
# Mon breast changes
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,400,"Ngozi noticed a change in her breast","Many lumps are not cancer. Only a doctor can tell","Tell Kova what you noticed. It tells you how soon to see a doctor.")
g=stick(d,420,FEET,S,c,la=(-30,-10),ra=(-120,-50),mouth='flat',face=0.5,hair=INK)
phone(d,*g['hands'][1])
bubble(d,600,y+10,150,120,"?",F(90),ORANGE,'#fff')
save('w53c-story-mon-breast-changes',im,y)
# Tue rash
im,d,dk=canvas('story','teal'); c='#fff'
y=text(d,dk,400,"Harmattan dust, and Musa's arm is itching","Skin rash? Check it on Kova","Kova asks a few short questions, then tells you what to watch for and when to see someone.")
import random; r=random.Random(5)
for _ in range(60):
    x=r.randint(60,1020); yy=r.randint(y+20,1480); d.ellipse((x,yy,x+9,yy+9),fill='#5E9890')
g=stick(d,520,FEET,S,c,la=(70,40),ra=(-60,-80),mouth='frown',cap=ORANGE)
hx,hy=g['hands'][0]
for k in range(3): d.line((hx+20+k*16,hy-40,hx+36+k*16,hy-60),fill=ORANGE,width=8)
save('w53c-story-tue-skin-rash',im,y)
# Wed crowd numbers
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,400,"Tunde and the crew are crossing over in a big crowd","Save these numbers before you go",bullets=["112 for emergencies","Kova: +234 810 429 4505","Each other's numbers"])
stick(d,250,FEET,0.85,c,la=(-30,-10),ra=(40,20),mouth='smile',hair=INK,face=0.4)
g=stick(d,520,FEET,0.85,c,la=(-30,-10),ra=(-150,10),mouth='smile')
phone(d,*g['hands'][1],s=1.1)
stick(d,790,FEET,0.85,c,la=(-40,-20),ra=(30,10),mouth='smile',cap=ORANGE,face=-0.4)
save('w53c-story-wed-crowd-numbers',im,y)
# Thu no drink drive
im,d,dk=canvas('story','teal'); c='#fff'
y=text(d,dk,400,"Crossover night. Tunde had a few drinks","So he's not driving","Never drink and drive. Eat before you drink and drink water in between.")
g=stick(d,250,FEET,S,c,la=(-30,-10),ra=(95,-5),mouth='smile',face=0.5)
hx,hy=g['hands'][1]
d.ellipse((hx+6,hy-20,hx+46,hy+20),outline=ORANGE,width=8); d.rectangle((hx+40,hy-6,hx+90,hy+6),fill=ORANGE)
stick(d,560,FEET,S,c,la=(-95,5),ra=(30,10),mouth='smile',hair='#fff',face=-0.5)
car(d,700,FEET-216,PALE)
save('w53c-story-thu-no-drink-drive',im,y)
# Fri New Year
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,400,"Happy New Year from Kova","Kova is open today too","Feeling unwell? Message Kova on WhatsApp, any time. Emergency? Call 112.")
confetti(d,(60,y+10,1020,y+260))
for i,(x,kw) in enumerate([(200,dict(hair=INK)),(420,dict()),(640,dict(gele=ORANGE)),(860,dict(cap=ORANGE))]):
    stick(d,x,FEET,0.8,c,la=(-150,-10),ra=(150,10),mouth='smile',**kw)
save('w53c-story-fri-new-year',im,y)
# Sat FAQ right care
im,d,dk=canvas('story','teal'); c='#fff'
y=text(d,dk,400,"You asked","How does Kova find the right care?",bullets=["First: danger signs","Next: what care fits","Then: care near you"])
g=stick(d,230,FEET,0.85,c,la=(-30,-10),ra=(-140,-30),mouth='smile',cap=ORANGE,face=0.5); phone(d,*g['hands'][1],col=ORANGE)
for i in range(7): d.ellipse((380+i*50,FEET-30,396+i*50,FEET-14),fill=ORANGE)
clinic(d,760,FEET-300,0.9,IVORY)
save('w53c-story-sat-faq-right-care',im,y)
# Sun back to work
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,400,"Back to work tomorrow, and Ngozi feels off","Feeling unwell after the holidays?","Check a symptom on Kova: headache, fever, belle pain, cough or cold, purging and more.")
d.ellipse((780,y+30,940,y+190),fill='#F3C56B')
g=stick(d,420,FEET,S,c,la=(35,5),ra=(-120,-50),mouth='frown',hair=INK,face=0.5); phone(d,*g['hands'][1])
hx,hy=g['hands'][0]; d.rounded_rectangle((hx-30,hy,hx+60,hy+70),radius=10,fill=ORANGE)
save('w53c-story-sun-back-to-work',im,y)
# Feed post
im,d,dk=canvas('post','ivory'); c=INK
fireworks(d,840,150,90,ORANGE); fireworks(d,980,250,60,'#7FB7AE')
y=text(d,dk,250,"Crossover night checklist","Cross over safely",bullets=["Eat before you drink","Drink water in between","Never drink and drive","More than a hangover? Confusion, vomiting that won't stop, slow or irregular breathing, or can't be woken: call 112 or go to the hospital"],ts=88,bs=46)
for x,kw in [(300,dict(hair=INK)),(540,dict()),(780,dict(gele=ORANGE))]:
    stick(d,x,1180,0.55,c,la=(-150,-10),ra=(150,10),mouth='smile',**kw)
save('w53c-post-wed-crossover-checklist-v2',im,y)
# Poll Tue crossover
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,420,"Crossover 2027","Where you go cross over?",ts=108)
fireworks(d,880,y+20,70,ORANGE)
for x,kw in [(230,dict(gele=ORANGE)),(450,dict(hair=INK)),(670,dict()),(890,dict(cap=ORANGE))]:
    stick(d,x,FEET,0.62,c,la=(-150,-10),ra=(150,10),mouth='smile',**kw)
footer(d,dk,'story',"Kova: free health guidance on WhatsApp. Link in bio.")
save('w53c-poll-tue-crossover',im,y)
# Poll Thu burns quiz
im,d,dk=canvas('story','teal'); c='#fff'
y=text(d,dk,420,"Quiz time","Tunde burnt his hand on the jollof pot. What goes on it first?",ts=96)
g=stick(d,300,FEET,0.7,c,la=(-150,-20),ra=(40,10),mouth='o',face=0.6)
hx,hy=g['hands'][0]
for k in range(3): d.line((hx-20+k*20,hy-30,hx-30+k*24,hy-60),fill=ORANGE,width=8)
pot(d,620,FEET-120,ORANGE)
footer(d,dk,'story',"Answer tomorrow. Kova is not a doctor. Emergency: call 112.")
save('w53c-poll-thu-burns-quiz',im,y)
# Answer Wed crossover
im,d,dk=canvas('story','teal'); c='#fff'
y=text(d,dk,400,"Church, party, house or street jam?","Wherever you cross over, keep Kova close","Eat before you drink, drink water in between, and never drink and drive.")
fireworks(d,880,y+90,70,ORANGE)
for x,kw in [(260,dict(hair='#fff')),(500,dict()),(740,dict(gele=ORANGE))]:
    g=stick(d,x,FEET,0.75,c,la=(-150,-10),ra=(150,10),mouth='smile',**kw)
save('w53c-story-wed-crossover-answer',im,y)
# Answer Fri burns
im,d,dk=canvas('story','ivory'); c=INK
y=text(d,dk,400,"Quiz answer","Cool running water","Cool a burn under clean running water for 20 minutes. No butter, oil or toothpaste. Large or deep burn, or on the face or hands? Go to the hospital.")
tap(d,760,y+30,TEAL)
stick(d,520,FEET,0.85,c,la=(-30,-10),ra=(95,-10),mouth='smile',face=0.5)
save('w53c-story-fri-burns-answer-v2',im,y)
