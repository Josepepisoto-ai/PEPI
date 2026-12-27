"""Muros notice for Thursday 31/12: weights room 7-13 hs, open Zumba 9 hs, toast 11 hs.
python build_aviso_31_12_muros.py        -> 1080x1350
python build_aviso_31_12_muros.py story  -> 1080x1920"""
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

d.text((W//2,410+S),"JUEVES 31/12",font=ANTON(140),fill=K,anchor="mm")
d.rectangle((60,500+S,W-60,690+S),fill=K)
d.text((W//2,548+S),"ABIERTO",font=OSW(46),fill=WH,anchor="mm")
d.text((W//2,630+S),"DE 7:00 A 13:00 HS",font=ANTON(92),fill=Y,anchor="mm")
d.text((W//2,745+S),"SALA DE MUSCULACIÓN",font=ANTON(64),fill=K,anchor="mm")

def item(y,hour,what,sub=None):
    d.rounded_rectangle((60,y,W-60,y+130),radius=22,fill=K)
    d.rounded_rectangle((60,y,300,y+130),radius=22,fill=WH)
    d.rectangle((280,y,300,y+130),fill=WH)
    d.text((180,y+65),hour,font=ANTON(76),fill=K,anchor="mm")
    if sub:
        d.text((340,y+48),what,font=ANTON(58),fill=Y,anchor="lm")
        d.text((340,y+100),sub,font=OSW(34),fill=WH,anchor="lm")
    else:
        d.text((340,y+65),what,font=ANTON(62),fill=Y,anchor="lm")
item(830+S,"9:00","CLASE DE ZUMBA","CON LA PROFE GABY · ABIERTA AL PÚBLICO")
item(1000+S,"11:00","¡BRINDIS DE FIN DE AÑO!")

d.rectangle((0,1210+S,W,H),fill=K)
d.text((W//2,1252+S),"WHATSAPP 3489 588703",font=OSW(46),fill=Y,anchor="mm")
d.text((W//2,1308+S),"AV. MITRE 926 · CAMPANA",font=OSW(34,500),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,"aviso-31-12-muros-historia.png" if STORY else "aviso-31-12-muros.png"),quality=95)
