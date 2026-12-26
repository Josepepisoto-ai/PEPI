"""Muros: only the weights room open, 9 to 12 hs.
python build_sala_musculacion_muros.py        -> 1080x1350 (feed / Meta ad)
python build_sala_musculacion_muros.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)
Y=(249,235,30); K=(14,14,14)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

# real photo of the Muros weights room fills the top part
P0=140 if STORY else 0   # story: photo starts lower so his head clears the top bar
PH=(B-520)-P0          # photo height; the yellow info block takes the rest
src=Image.open(os.path.join(here,"fotos","remo-sentado-sala.jpg")).convert("RGB")
sc=max(W/src.width,PH/src.height); src=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=min(max(0,round(1250*sc)-W//2),src.width-W); oy=0   # centred on the athlete
ph=ImageEnhance.Contrast(src.crop((ox,oy,ox+W,oy+PH))).enhance(1.05)
img=Image.new("RGBA",(W,H),K+(255,)); img.paste(ph,(0,P0))
ov=Image.new("RGBA",(W,H)); od=ImageDraw.Draw(ov)
for y in range(P0+(160 if STORY else 260)):
    od.line([(0,y),(W,y)],fill=K+(int(200*max(0,1-y/(P0+(160 if STORY else 260)))),))
img=Image.alpha_composite(img,ov); d=ImageDraw.Draw(img)

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((260,150),Image.LANCZOS)
img.alpha_composite(logo,(46,T+30)); d=ImageDraw.Draw(img)
f=ANTON(70); t="¡VENÍ A ENTRENAR!"; tw=d.textlength(t,font=f)+60
d.rectangle((46,T+190,46+tw,T+290),fill=Y)   # under the logo, clear of his head
d.text((46+tw/2,T+240),t,font=f,fill=K,anchor="mm")

# slanted yellow info block
yb=P0+PH-60
d.polygon([(0,yb+60),(W,yb),(W,H),(0,H)],fill=Y)   # story: yellow runs to the bottom edge
d.text((W//2,yb+130),"SOLO SALA DE",font=ANTON(84),fill=K,anchor="mm")
d.text((W//2,yb+240),"MUSCULACIÓN",font=ANTON(138),fill=K,anchor="mm")
d.rectangle((90,yb+330,W-90,yb+440),fill=K)
bt="SÁBADO 26/12 · DE 9 A 12 HS"; bf=ANTON(84)
while d.textlength(bt,font=bf)>W-240: bf=bf.font_variant(size=bf.size-2)
d.text((W//2,yb+385),bt,font=bf,fill=Y,anchor="mm")
d.text((W//2,yb+500),"WHATSAPP 3489 588703 · AV. MITRE 926, CAMPANA",font=OSW(34),fill=K,anchor="mm")
img.convert("RGB").save(os.path.join(here,"sala-musculacion-muros-historia.png" if STORY else "sala-musculacion-muros.png"),quality=95)
