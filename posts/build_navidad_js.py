"""JS Personal Trainer Christmas post (motivational).
python build_navidad_js.py        -> 1080x1350
python build_navidad_js.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys, random
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)
Y=(255,196,0); GOLD=(214,170,72); BG=(10,10,12)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
SCRIPT=lambda sz: ImageFont.truetype(os.path.join(fd,"dancing-script-latin-700-normal.woff"),sz)
F=lambda n,sz: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}.otf",sz)

src=Image.open(os.path.join(here,"fotos","constante-sin-texto.jpg")).convert("RGB")
sc=max(W/src.width,H/src.height); src=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=(src.width-W)//2; oy=(src.height-H)//2 if STORY else round(src.height*0.04)
img=src.crop((ox,oy,ox+W,oy+H)).convert("RGBA")
# darken the right side (copy) and the bottom (signature)
ov=Image.new("RGBA",(W,H)); od=ImageDraw.Draw(ov)
for x in range(W):
    a=int(170*max(0,(x-W*0.42)/(W*0.58)))
    od.line([(x,0),(x,H)],fill=BG+(a,))
img=Image.alpha_composite(img,ov)
ov=Image.new("RGBA",(W,H)); od=ImageDraw.Draw(ov)
for y in range(H):
    if y>B-260: od.line([(0,y),(W,y)],fill=BG+(int(220*min(1,(y-B+260)/200)),))
img=Image.alpha_composite(img,ov)

# falling snow and warm bokeh
rnd=random.Random(25); sn=Image.new("RGBA",(W,H)); sd=ImageDraw.Draw(sn)
for _ in range(160):
    x,y,r=rnd.randrange(W),rnd.randrange(H),rnd.choice([2,2,3,3,4,5])
    sd.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,rnd.randrange(90,210)))
for _ in range(25):
    x,y,r=rnd.randrange(W//2,W),rnd.randrange(T,T+700),rnd.randrange(8,20)
    sd.ellipse((x-r,y-r,x+r,y+r),fill=GOLD+(rnd.randrange(50,110),))
img=Image.alpha_composite(img,sn.filter(ImageFilter.GaussianBlur(1.2)))

logo=Image.open(os.path.join(here,"logo-js.png")).convert("RGBA"); logo.thumbnail((170,170),Image.LANCZOS)
img.alpha_composite(logo,(W-40-logo.width,T+24))
d=ImageDraw.Draw(img)

x=W-60; y=T+(260 if STORY else 230)
d.text((x,y),"ESTA NAVIDAD,",font=ANTON(72),fill="white",anchor="ra")
d.text((x,y+85),"EL MEJOR REGALO",font=ANTON(72),fill="white",anchor="ra")
d.text((x,y+170),"ES CUIDARTE.",font=ANTON(104),fill="white",anchor="ra")
d.line((x-430,y+330,x,y+320),fill="white",width=4)
d.text((x+6,y+350),"¡Feliz",font=SCRIPT(112),fill=Y,anchor="ra")
d.text((x+6,y+462),"Navidad!",font=SCRIPT(118),fill=Y,anchor="ra")

d.text((W//2,B-150),"Gracias por entrenar conmigo este año 💛".replace(" 💛",""),font=F("Inter-SemiBold",34),fill="white",anchor="mm")
d.line((60,B-100,W-60,B-100),fill=(70,70,70),width=2)
d.text((60,B-70),"JS Personal Trainer",font=F("Inter-SemiBold",28),fill=(230,230,230))
fh=F("Inter-ExtraBold",28); hd="@pf_jose_pepi_soto"; hx=W-60-d.textlength(hd,font=fh)
d.text((W-60,B-70),hd,font=fh,fill=GOLD,anchor="ra")
ix=hx-46; iy=B-70   # Instagram glyph
d.rounded_rectangle((ix,iy,ix+34,iy+34),radius=10,outline=GOLD,width=3)
d.ellipse((ix+9,iy+9,ix+25,iy+25),outline=GOLD,width=3); d.ellipse((ix+24,iy+5,ix+29,iy+10),fill=GOLD)
img.convert("RGB").save(os.path.join(here,"navidad-js-historia.png" if STORY else "navidad-js.png"),quality=95)
