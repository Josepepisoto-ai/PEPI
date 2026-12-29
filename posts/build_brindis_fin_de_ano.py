"""Year-end toast invitation (Thu 31/12, 11:00, Muros).
python build_brindis_fin_de_ano.py        -> 1080x1350 (feed / Meta ad)
python build_brindis_fin_de_ano.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys, random
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)   # story safe zones
GOLD=(246,196,80); Y=(249,235,30); BG=(12,9,6)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)
SCRIPT=lambda sz: ImageFont.truetype(os.path.join(fd,"dancing-script-latin-700-normal.woff"),sz)

img=Image.new("RGBA",(W,H),BG+(255,))
# gold sparkles over the dark background
rnd=random.Random(31); sp=Image.new("RGBA",(W,H)); sd=ImageDraw.Draw(sp)
for _ in range(90):
    x,y,r=rnd.randrange(W),rnd.randrange(H),rnd.randrange(3,13)
    sd.ellipse((x-r,y-r,x+r,y+r),fill=GOLD+(rnd.randrange(40,130),))
img=Image.alpha_composite(img,sp.filter(ImageFilter.GaussianBlur(3)))

# toast photo: only the clinking-glasses part of the reference, clear of its own texts
ph=Image.open(os.path.join(here,"fotos","brindis-referencia.png")).convert("RGB").crop((150,318,1104,745))   # ends above the reference's own headline
pw=W; phh=round(ph.height*pw/ph.width); ph=ph.resize((pw,phh),Image.LANCZOS)
py=T+(210 if STORY else 190)
mask=Image.new("L",ph.size,255); md=ImageDraw.Draw(mask)
for i in range(90):   # fade top and bottom into the background
    v=int(255*i/90); md.line([(0,i),(pw,i)],fill=v); md.line([(0,phh-1-i),(pw,phh-1-i)],fill=v)
img.paste(ph,(0,py),mask)
d=ImageDraw.Draw(img)

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((300,170),Image.LANCZOS)
img.alpha_composite(logo,((W-logo.width)//2,T+20))
d=ImageDraw.Draw(img)

y=py+phh+(70 if STORY else 20)
d.text((W//2,y+60),"¡Brindemos juntos!",font=SCRIPT(118),fill=GOLD,anchor="mm")
d.text((W//2,y+175),"DESPEDIMOS EL 2026 EN MUROS",font=ANTON(70),fill="white",anchor="mm")
d.line((W//2-300,y+240,W//2+300,y+240),fill=GOLD,width=3)
d.text((W//2,y+320),"JUEVES 31/12 · 11:00 HS",font=ANTON(96),fill=GOLD,anchor="mm")
d.text((W//2,y+410),"Gracias a nuestros socios, profes y a toda la comunidad",font=OSW(34,500),fill=(230,225,210),anchor="mm")
d.text((W//2,B-50),"MUROS GYM FITNESS · AV. MITRE 926 · WHATSAPP 3489 588703",font=OSW(32),fill=Y,anchor="mm")
img.convert("RGB").save(os.path.join(here,"brindis-fin-de-ano-historia.png" if STORY else "brindis-fin-de-ano.png"),quality=95)
