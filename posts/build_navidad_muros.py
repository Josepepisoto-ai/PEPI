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

def kettlebell(cx,cy,r,body,text_col,day):
    # ribbon from the garland
    d.line((cx,gy(cx)+10,cx,cy-r-int(r*0.9)),fill=WHITE,width=6)
    d.polygon([(cx,cy-r-int(r*.9)),(cx-64,cy-r-int(r*.9)-40),(cx-56,cy-r-int(r*.9)+18)],fill=WHITE)
    d.polygon([(cx,cy-r-int(r*.9)),(cx+64,cy-r-int(r*.9)-40),(cx+56,cy-r-int(r*.9)+18)],fill=WHITE)
    # handle, then body
    hw=int(r*0.62); ht=int(r*0.95)
    d.rounded_rectangle((cx-hw,cy-r-ht,cx+hw,cy-r*0.35),radius=hw,outline=body,width=int(r*0.26))
    shade=tuple(max(0,v-45) for v in body)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=shade)
    d.ellipse((cx-r+6,cy-r,cx+r-10,cy+r-10),fill=body)
    d.rectangle((cx-int(r*.55),cy+r-22,cx+int(r*.55),cy+r+4),fill=shade)
    d.ellipse((cx-r*0.55,cy-r*0.7,cx-r*0.25,cy-r*0.45),fill=(255,255,255,110))
    d.text((cx,cy-8),day,font=ANTON(int(r*0.95)),fill=text_col,anchor="mm")
    d.text((cx,cy+r*0.55),"DIC",font=OSW(int(r*0.3)),fill=text_col,anchor="mm")

r=140
kettlebell(290,T+(450 if not STORY else 500),r,Y,BG,"24")
kettlebell(790,T+(510 if not STORY else 560),r,WHITE,BG,"25")

y=T+(790 if not STORY else 850)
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
