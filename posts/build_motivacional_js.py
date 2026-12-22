"""Motivational post (JS Personal Trainer): "Hoy lo dejé todo".
python build_motivacional_js.py        -> 1080x1350
python build_motivacional_js.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)
GOLD=(214,170,72); Y=(255,196,0); BG=(12,10,8)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
F=lambda n,sz: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}.otf",sz)

src=Image.open(os.path.join(here,"fotos","descanso-post-entreno.jpg")).convert("RGB")
sc=max(W/src.width,H/src.height); src=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=(src.width-W)//2+(0 if STORY else 40); oy=0
img=src.crop((ox,oy,ox+W,oy+H)).convert("RGBA")
ov=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(ov)
for y in range(H):
    a=int(170*max(0,1-(y-T)/300)) if y<T+300 else 0
    g0=B-560
    if y>g0: a=max(a,int(235*min(1,(y-g0)/280)))
    d.line([(0,y),(W,y)],fill=BG+(a,))
img=Image.alpha_composite(img,ov)
logo=Image.open(os.path.join(here,"logo-js.png")).convert("RGBA"); logo.thumbnail((190,190),Image.LANCZOS)
img.alpha_composite(logo,(W-45-logo.width,T+22))
d=ImageDraw.Draw(img)

y=B-430
d.text((60,y),"HOY",font=ANTON(120),fill="white")
d.text((60,y+125),"LO DEJÉ TODO.",font=ANTON(120),fill=Y)
d.text((62,y+275),"Cada gota de sudor es un paso más cerca de tu mejor versión.",font=F("Inter-SemiBold",30),fill=(235,235,235))
d.line((60,B-70,W-60,B-70),fill=(70,70,70),width=2)
d.text((60,B-50),"Entrená con JS Personal Trainer",font=F("Inter-SemiBold",28),fill=(230,230,230))
fh=F("Inter-ExtraBold",28); hd="@pf_jose_pepi_soto"; hx=W-60-d.textlength(hd,font=fh)
d.text((W-60,B-50),hd,font=fh,fill=GOLD,anchor="ra")
ix=hx-46; iy=B-50   # Instagram glyph
d.rounded_rectangle((ix,iy,ix+34,iy+34),radius=10,outline=GOLD,width=3)
d.ellipse((ix+9,iy+9,ix+25,iy+25),outline=GOLD,width=3); d.ellipse((ix+24,iy+5,ix+29,iy+10),fill=GOLD)
img.convert("RGB").save(os.path.join(here,"motivacional-lo-deje-todo-historia.png" if STORY else "motivacional-lo-deje-todo.png"),quality=95)
