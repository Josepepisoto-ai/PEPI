"""Holiday hours for Muros (24/12 and 31/12, 7:00 to 13:00).
python build_horarios_fiestas_muros.py        -> 1080x1350 (feed / Meta ad)
python build_horarios_fiestas_muros.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
NOEL="noel" in sys.argv[1:]   # python build_horarios_fiestas_muros.py noel [story] -> Santa photo version
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)   # story safe zones
Y=(249,235,30); K=(14,10,6); BG=(20,12,6)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

src=Image.open(os.path.join(here,"fotos","papa-noel-gym.webp" if NOEL else "arbol-navidad-pesas.jpg")).convert("RGB")
# blurred, darkened copy fills the canvas; the whole photo (tree, star and gifts) sits on top, uncropped
sc=max(W/src.width,H/src.height); bg=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=(bg.width-W)//2; bg=bg.crop((ox,0,ox+W,H)).filter(ImageFilter.GaussianBlur(30))
img=Image.alpha_composite(bg.convert("RGBA"),Image.new("RGBA",(W,H),BG+(150,)))
if not NOEL: src=src.crop((40,10,990,1420))   # tight on the tree, drop the light curtains, so it can be bigger
TOP=60 if STORY else 0; PH=(B-(420 if not NOEL else 500))-TOP   # story: the photo may run under the top bar, only text must stay clear          # photo area ends where the copy begins
fg=src.resize((round(src.width*PH/src.height),PH),Image.LANCZOS)
fx=(W-fg.width)//2
mask=Image.new("L",fg.size,255); md=ImageDraw.Draw(mask)
for i in range(50):   # soft side edges
    v=int(255*i/50); md.line([(i,0),(i,PH)],fill=v); md.line([(fg.width-1-i,0),(fg.width-1-i,PH)],fill=v)
for i in range(120):  # and a soft bottom edge into the copy
    md.line([(0,PH-1-i),(fg.width,PH-1-i)],fill=min(255,int(255*i/120)))
img.paste(fg,(fx,TOP),mask)
logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA")
logo.thumbnail((200,115),Image.LANCZOS)
img.alpha_composite(logo,(28,T+28))   # in the blurred margin, clear of the tree
d=ImageDraw.Draw(img)

C=not NOEL   # compact copy block for the tree version, to give the tree more room
y=B-(370 if C else 425)
d.text((W//2,y),"HORARIOS DE FIESTAS",font=ANTON(92 if C else 104),fill="white",anchor="mm")
f=ANTON(68 if C else 78)
for i,(day,date) in enumerate([("JUEVES","24/12"),("JUEVES","31/12")]):
    cx=W//2+(-250 if i==0 else 250); yy=y+(62 if C else 75); bh=130 if C else 150
    d.rounded_rectangle((cx-225,yy,cx+225,yy+bh),radius=22,fill=Y)
    d.text((cx,yy+(34 if C else 40)),day,font=OSW(36 if C else 40),fill=K,anchor="mm")
    d.text((cx,yy+(88 if C else 100)),date,font=f,fill=K,anchor="mm")
d.text((W//2,y+(262 if C else 300)),"DE 7:00 A 13:00 HS",font=ANTON(100 if C else 112),fill=Y,anchor="mm")
d.text((W//2,y+(345 if C else 395)),"WHATSAPP 3489 588703  ·  AV. MITRE 926",font=OSW(38),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,("horarios-fiestas-noel" if NOEL else "horarios-fiestas-muros")+("-historia.png" if STORY else ".png")),quality=95)
