"""Holiday hours for Muros (24/12 and 31/12, 7:00 to 13:00).
python build_horarios_fiestas_muros.py        -> 1080x1350 (feed / Meta ad)
python build_horarios_fiestas_muros.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)   # story safe zones
Y=(249,235,30); K=(14,10,6); BG=(20,12,6)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

src=Image.open(os.path.join(here,"fotos","arbol-navidad-pesas.jpg")).convert("RGB")
sc=max(W/src.width,H/src.height); bgp=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
ox=(bgp.width-W)//2; oy=0
img=bgp.crop((ox,oy,ox+W,oy+H)).convert("RGBA")
g0=B-640   # copy block starts here; photo fades to dark below it
ov=Image.new("RGBA",(W,H)); od=ImageDraw.Draw(ov)
for y in range(H):
    a=int(170*max(0,1-(y-T)/260)) if y<T+260 else 0
    if y>g0: a=max(a,int(235*min(1,(y-g0)/300)))
    od.line([(0,y),(W,y)],fill=BG+(a,))
img=Image.alpha_composite(img,ov)
logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA")
logo.thumbnail((300,170),Image.LANCZOS)
lx,ly=(W-logo.width)//2,T+28
halo=Image.new("RGBA",(W,H)); ImageDraw.Draw(halo).ellipse((lx-60,ly-40,lx+logo.width+60,ly+logo.height+40),fill=BG+(190,))
img=Image.alpha_composite(img,halo.filter(ImageFilter.GaussianBlur(30)))
img.alpha_composite(logo,(lx,ly))
d=ImageDraw.Draw(img)

y=B-470
d.text((W//2,y),"HORARIOS DE FIESTAS",font=ANTON(104),fill="white",anchor="mm")
f=ANTON(78)
for i,(day,date) in enumerate([("JUEVES","24/12"),("JUEVES","31/12")]):
    cx=W//2+(-250 if i==0 else 250); yy=y+75
    d.rounded_rectangle((cx-225,yy,cx+225,yy+150),radius=22,fill=Y)
    d.text((cx,yy+40),day,font=OSW(40),fill=K,anchor="mm")
    d.text((cx,yy+100),date,font=f,fill=K,anchor="mm")
d.text((W//2,y+300),"DE 7:00 A 13:00 HS",font=ANTON(112),fill=Y,anchor="mm")
d.text((W//2,y+395),"WHATSAPP 3489 588703  ·  AV. MITRE 926",font=OSW(38),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,"horarios-fiestas-muros-historia.png" if STORY else "horarios-fiestas-muros.png"),quality=95)
