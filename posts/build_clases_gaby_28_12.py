"""Muros notice: Gaby's classes today, Monday 28/12.
python build_clases_gaby_28_12.py        -> 1080x1350
python build_clases_gaby_28_12.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
S=200 if STORY else 0   # story: push content below the top safe zone
Y=(249,235,30); K=(14,14,14); WH=(245,242,232)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

img=Image.new("RGBA",(W,H),Y+(255,))
d=ImageDraw.Draw(img)
d.polygon([(0,0),(W,0),(W,270+S),(0,330+S)],fill=K)
logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((340,190),Image.LANCZOS)
img.alpha_composite(logo,((W-logo.width)//2,40+(240 if STORY else 0))); d=ImageDraw.Draw(img)

d.text((W//2,410+S),"HOY LUNES 28/12",font=ANTON(124),fill=K,anchor="mm")
f=ANTON(64); t="CLASES CON LA PROFE GABY"; tw=d.textlength(t,font=f)+70
d.rectangle((W//2-tw/2,495+S,W//2+tw/2,590+S),fill=K)
d.text((W//2,542+S),t,font=f,fill=Y,anchor="mm")

# Gaby, cut out from her photo, standing on the right of the class list
g=Image.open(os.path.join(here,"fotos","gaby-zumba-recorte.png")).convert("RGBA"); g=g.crop(g.getbbox())
gh=1210-615; g=g.resize((round(g.width*gh/g.height),gh),Image.LANCZOS)
sh=Image.new("RGBA",(W,H)); sh.paste((0,0,0,90),(W-g.width-5,615+S+10),g.split()[3])
from PIL import ImageFilter
img=Image.alpha_composite(img,sh.filter(ImageFilter.GaussianBlur(10)))
img.alpha_composite(g,(W-g.width-15,615+S)); d=ImageDraw.Draw(img)   # whole raised hand stays in frame

def item(y,hour,what):
    x1=650
    d.rounded_rectangle((60,y,x1,y+140),radius=22,fill=K)
    d.rounded_rectangle((60,y,260,y+140),radius=22,fill=WH)
    d.rectangle((240,y,260,y+140),fill=WH)
    d.text((160,y+70),hour,font=ANTON(66),fill=K,anchor="mm")
    f=ANTON(66)
    while d.textlength(what,font=f)>x1-300: f=f.font_variant(size=f.size-2)
    d.text((290,y+70),what,font=f,fill=Y,anchor="lm")
item(640+S,"14 HS","ZUMBA")
item(810+S,"15 HS","STRETCHING")
item(980+S,"18 HS","PILATES MAT")

d.rectangle((0,1210+S,W,H),fill=K)
d.text((W//2,1252+S),"WHATSAPP 3489 588703",font=OSW(46),fill=Y,anchor="mm")
d.text((W//2,1308+S),"AV. MITRE 926 · CAMPANA",font=OSW(34,500),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,"clases-gaby-28-12-historia.png" if STORY else "clases-gaby-28-12.png"),quality=95)
