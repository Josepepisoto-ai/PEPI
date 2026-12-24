"""Muros Christmas greeting card, with kettlebell ornaments.
python build_navidad_muros.py        -> 1080x1350
python build_navidad_muros.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys, math, random
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)   # story safe zones
Y=(249,235,30); BG=(16,14,12); WHITE=(245,242,232); GREEN=(36,92,52)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)
SCRIPT=lambda sz: ImageFont.truetype(os.path.join(fd,"dancing-script-latin-700-normal.woff"),sz)
rnd=random.Random(24)

img=Image.new("RGBA",(W,H),BG+(255,))
# soft warm glow behind the ornaments
gl=Image.new("RGBA",(W,H)); ImageDraw.Draw(gl).ellipse((-200,T-100,W+200,T+900),fill=(80,60,20,120))
img=Image.alpha_composite(img,gl.filter(ImageFilter.GaussianBlur(120)))

# pine garland across the top: many short needle strokes along a sagging curve
gar=Image.new("RGBA",(W,H)); gd=ImageDraw.Draw(gar)
top=T-40 if STORY else 0
def gy(x): return top+70+40*math.sin(math.pi*x/W)
for _ in range(6000):
    x=rnd.uniform(-40,W+40); y=gy(x)+rnd.gauss(0,42)
    ang=rnd.uniform(0,2*math.pi); L=rnd.uniform(22,46)
    k=rnd.uniform(0.55,1.45); c=tuple(min(255,int(v*k)) for v in GREEN)
    gd.line((x,y,x+L*math.cos(ang),y+L*math.sin(ang)),fill=c+(255,),width=4)
img=Image.alpha_composite(img,gar)
# warm lights on the garland
li=Image.new("RGBA",(W,H)); ld=ImageDraw.Draw(li)
for i in range(26):
    x=i*W/21+rnd.uniform(-15,15); y=gy(x)+rnd.uniform(-25,30)
    ld.ellipse((x-24,y-24,x+24,y+24),fill=(255,205,100,80)); ld.ellipse((x-7,y-7,x+7,y+7),fill=(255,240,190,255))
img=Image.alpha_composite(img,li.filter(ImageFilter.GaussianBlur(1.5)))
d=ImageDraw.Draw(img)

def kettlebell(cx,cy,r,body,text_col,day=None):
    # kettlebell ornament: handle, body, highlight, optional date
    hw=int(r*0.62); ht=int(r*0.95)
    d.line((cx,cy-r-ht-14,cx,cy-r-ht+8),fill=WHITE,width=max(2,r//18))
    d.rounded_rectangle((cx-hw,cy-r-ht,cx+hw,cy-r*0.35),radius=hw,outline=body,width=max(3,int(r*0.26)))
    shade=tuple(max(0,v-45) for v in body)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=shade)
    d.ellipse((cx-r+r//20,cy-r,cx+r-r//12,cy+r-r//12),fill=body)
    d.ellipse((cx-r*0.55,cy-r*0.7,cx-r*0.25,cy-r*0.45),fill=(255,255,255,110))
    if day:
        d.text((cx,cy-r*0.1),day,font=ANTON(int(r*0.95)),fill=text_col,anchor="mm")
        d.text((cx,cy+r*0.55),"DIC",font=OSW(int(r*0.3)),fill=text_col,anchor="mm")

def tree(cx,top,h):
    # three tiers of pine, trunk, star, lights and kettlebell ornaments
    w=h*0.78
    d.rectangle((cx-h*0.06,top+h*0.88,cx+h*0.06,top+h),fill=(110,70,40))
    tiers=[(0.10,0.42,0.50),(0.30,0.66,0.72),(0.50,0.92,1.0)]
    for t0,t1,wf in tiers:
        y0,y1,hw=top+h*t0,top+h*t1,w*wf/2
        d.polygon([(cx,y0),(cx-hw,y1),(cx+hw,y1)],fill=(30,105,55))
        d.polygon([(cx,y0),(cx-hw,y1),(cx-hw*0.15,y1)],fill=(24,85,45))
    # star
    R,r2=h*0.075,h*0.032; sy=top+h*0.08
    pts=[(cx+(R if i%2==0 else r2)*math.sin(math.pi*i/5),sy-(R if i%2==0 else r2)*math.cos(math.pi*i/5)) for i in range(10)]
    d.polygon(pts,fill=Y)
    # light strings
    for k,(t,wf) in enumerate([(0.34,0.36),(0.58,0.58),(0.83,0.86)]):
        for i in range(9):
            u=i/8-0.5; x=cx+u*w*wf; y=top+h*t+abs(u)*-30+ (u*u)*60
            d.ellipse((x-6,y-6,x+6,y+6),fill=(255,236,170))
    ornaments=[(cx-w*0.16,top+h*0.47,h*0.075,Y,"24"),(cx+w*0.2,top+h*0.72,h*0.075,WHITE,"25"),
               (cx+w*0.06,top+h*0.27,h*0.035,(220,40,50),None),(cx-w*0.3,top+h*0.78,h*0.035,(220,40,50),None),
               (cx+w*0.36,top+h*0.86,h*0.03,Y,None)]
    for ox,oy,orr,col,day in ornaments: kettlebell(ox,oy,orr,col,BG,day)

def santa(cx,by,h):
    # simple flat Santa, standing, h = height from boots to hat tip
    s=h/560; RED=(205,35,45); RED2=(165,25,35); SKIN=(245,205,175); WH=(250,248,240); BK=(25,22,22)
    E=lambda x0,y0,x1,y1,c: d.ellipse((cx+x0*s,by-y0*s,cx+x1*s,by-y1*s),fill=c)
    R_=lambda x0,y0,x1,y1,c,rad=0: d.rounded_rectangle((cx+x0*s,by-y0*s,cx+x1*s,by-y1*s),radius=rad*s,fill=c)
    E(-110,40,-20,0,BK); E(20,40,110,0,BK)                    # boots
    E(-170,310,170,20,RED2); E(-160,310,150,30,RED)           # body
    E(-235,280,-140,140,RED); E(140,280,235,140,RED)          # arms
    E(-245,165,-170,105,BK); E(170,165,245,105,BK)            # gloves
    R_(-245,180,-150,150,WH,14); R_(150,180,245,150,WH,14)    # cuffs
    R_(-150,70,150,30,WH,20)                                  # bottom fur
    R_(-12,300,12,70,WH,8)                                    # front fur line
    R_(-168,175,168,130,BK,6); R_(-34,180,34,125,Y,8); R_(-18,166,18,139,BK,4)   # belt + buckle
    E(-80,420,80,270,SKIN)                                    # face
    E(-120,350,120,190,WH); E(-60,300,60,170,WH)              # beard
    E(-62,345,0,312,WH); E(0,345,62,312,WH)                   # moustache
    E(-14,362,14,338,(235,150,140))                           # nose
    d.arc((cx-42*s,by-388*s,cx-18*s,by-372*s),200,340,fill=BK,width=max(2,int(5*s)))   # happy closed eyes
    d.arc((cx+18*s,by-388*s,cx+42*s,by-372*s),200,340,fill=BK,width=max(2,int(5*s)))
    E(-62,365,-36,345,(240,160,150)); E(36,365,62,345,(240,160,150))   # cheeks
    d.polygon([(cx-90*s,by-410*s),(cx+90*s,by-410*s),(cx+150*s,by-520*s),(cx+30*s,by-500*s)],fill=RED)  # hat
    R_(-100,440,100,400,WH,20)                                # hat fur
    E(125,550,185,495,WH)                                     # pompom

if STORY: tree(300,T+150,640); santa(790,T+760,560)
else:     tree(290,150,600); santa(800,710,520)

y=T+(820 if not STORY else 880)
d.text((W//2,y),"¡Feliz Navidad!",font=SCRIPT(160),fill=Y,anchor="mm")
lines=["Gracias por elegirnos y por entrenar con nosotros.","Que esta Navidad llegue llena de abrazos."]
for i,l in enumerate(lines): d.text((W//2,y+140+i*58),l,font=OSW(46,500),fill=WHITE,anchor="mm")
d.text((W//2,y+300),"¡QUE LA DISFRUTES CON LOS QUE MÁS QUERÉS!",font=OSW(36),fill=Y,anchor="mm")

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((200,115),Image.LANCZOS)
fy=B-(70 if STORY else 150)   # story: logo sits just above the bottom safe zone
img.alpha_composite(logo,(W//2-logo.width-20,fy))
d=ImageDraw.Draw(img)
d.text((W//2+10,fy+38),"Con cariño,",font=OSW(32,500),fill=WHITE,anchor="lm")
d.text((W//2+10,fy+80),"el equipo de Muros",font=OSW(36),fill=WHITE,anchor="lm")
img.convert("RGB").save(os.path.join(here,"navidad-muros-historia.png" if STORY else "navidad-muros.png"),quality=95)
