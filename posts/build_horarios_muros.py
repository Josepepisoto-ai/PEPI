"""Muros weights-room opening hours.
python build_horarios_muros.py        -> 1080x1350
python build_horarios_muros.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)
Y=(249,235,30); K=(14,14,14); WH=(245,242,232)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

# background: the real Muros weights room, blurred and darkened so the hours read first
src=Image.open(os.path.join(here,"fotos","remo-sentado-sala.jpg")).convert("RGB")
sc=max(W/src.width,H/src.height); src=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=(src.width-W)//2; img=src.crop((ox,0,ox+W,H)).filter(ImageFilter.GaussianBlur(6))
img=ImageEnhance.Brightness(img).enhance(0.35).convert("RGBA")
d=ImageDraw.Draw(img)

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((340,190),Image.LANCZOS)
img.alpha_composite(logo,((W-logo.width)//2,T+(0 if STORY else 40))); d=ImageDraw.Draw(img)

y=T+(275 if STORY else 290)
d.text((W//2,y),"HORARIOS",font=OSW(46),fill=WH,anchor="mm")
d.text((W//2,y+105),"SALA DE",font=ANTON(120),fill=Y,anchor="mm")
d.text((W//2,y+235),"MUSCULACIÓN",font=ANTON(150),fill=Y,anchor="mm")

def row(y,days,hours):
    d.rounded_rectangle((90,y,W-90,y+200),radius=26,fill=(14,14,14,215))
    d.rounded_rectangle((90,y,104,y+200),radius=7,fill=Y)
    d.text((W//2,y+62),days,font=ANTON(64),fill=WH,anchor="mm")
    d.text((W//2,y+145),hours,font=ANTON(92),fill=Y,anchor="mm")
gap=235 if STORY else 225
row(y+370,"LUNES A VIERNES","7:00 A 21:30 HS")
row(y+370+gap,"SÁBADOS","9:00 A 12:00 HS")

d.text((W//2,B-90),"WHATSAPP 3489 588703",font=OSW(46),fill=Y,anchor="mm")
d.text((W//2,B-38),"AV. MITRE 926 · CAMPANA",font=OSW(34,500),fill=WH,anchor="mm")
img.convert("RGB").save(os.path.join(here,"horarios-muros-historia.png" if STORY else "horarios-muros.png"),quality=95)
