"""Open Zumba class + toast to close 2026 (Thu 31/12, 9:00, Muros).
python build_zumba_fin_de_ano.py        -> 1080x1350 (feed / Meta ad)
python build_zumba_fin_de_ano.py story  -> 1080x1920"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os, sys, random
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]
W,H=(1080,1920) if STORY else (1080,1350)
T,B=(250,1540) if STORY else (0,1350)   # story safe zones
Y=(249,235,30); GOLD=(255,200,90); BG=(14,8,30)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

# background: the fireworks sky only (no crowd), darkened, plus gold bokeh
sky=Image.open(os.path.join(here,"fotos","fuegos-artificiales.jpg")).convert("RGB").crop((0,0,870,1100))
sc=max(W/sky.width,H/sky.height); sky=sky.resize((round(sky.width*sc),round(sky.height*sc)),Image.LANCZOS)
ox=(sky.width-W)//2; sky=sky.crop((ox,0,ox+W,H))
img=Image.alpha_composite(ImageEnhance.Brightness(sky).enhance(0.75).convert("RGBA"),Image.new("RGBA",(W,H),BG+(120,)))
rnd=random.Random(2026); bk=Image.new("RGBA",(W,H)); bd=ImageDraw.Draw(bk)
for _ in range(70):
    x,y,r=rnd.randrange(W),rnd.randrange(H),rnd.randrange(4,16)
    bd.ellipse((x-r,y-r,x+r,y+r),fill=GOLD+(rnd.randrange(60,150),))
img=Image.alpha_composite(img,bk.filter(ImageFilter.GaussianBlur(3)))
d=ImageDraw.Draw(img)

# faint "2026" behind Gaby
big=Image.new("RGBA",(W,H)); ImageDraw.Draw(big).text((W//2,T+(700 if STORY else 640)),"2026",font=ANTON(430),fill=(255,255,255,30),anchor="mm")
img=Image.alpha_composite(img,big)

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((210,120),Image.LANCZOS)
img.alpha_composite(logo,(46,T+34))
d=ImageDraw.Draw(img)
ty=T+(30 if STORY else 50)
d.text((W-60,ty),"CLASE ABIERTA",font=ANTON(92),fill="white",anchor="ra")
d.text((W-60,ty+100),"DE ZUMBA",font=ANTON(128),fill=Y,anchor="ra")

# Gaby, cut out of her original background
g=Image.open(os.path.join(here,"fotos","gaby-zumba-recorte.png")).convert("RGBA")
a=g.split()[3].filter(ImageFilter.GaussianBlur(1)); g.putalpha(a)
g=g.crop(g.getbbox())
gtop=ty+(265 if STORY else 235); gh=(B-290)-gtop   # Gaby fills the space between the title and the info block
g=g.resize((round(g.width*gh/g.height),gh),Image.LANCZOS)
gx=(W-g.width)//2+20; gy=gtop
glow=Image.new("RGBA",(W,H)); glow.paste((255,190,80,200),(gx,gy),g.split()[3])
img=Image.alpha_composite(img,glow.filter(ImageFilter.GaussianBlur(26)))
img.alpha_composite(g,(gx,gy))

# toast badge
bb=Image.new("RGBA",(360,96),Y+(255,)); ImageDraw.Draw(bb).text((180,48),"¡Y BRINDIS!",font=ANTON(62),fill=BG,anchor="mm")
bb=bb.rotate(8,expand=True,resample=Image.BICUBIC)
img.alpha_composite(bb,(40,gy+40))

# bottom info, over a dark fade
fade=Image.new("RGBA",(W,H)); fd_=ImageDraw.Draw(fade); f0=B-340
for y in range(f0,H): fd_.line([(0,y),(W,y)],fill=BG+(int(235*min(1,(y-f0)/150)),))
img=Image.alpha_composite(img,fade); d=ImageDraw.Draw(img)
d.text((W//2,B-255),"¡CERRAMOS EL 2026 BAILANDO!",font=OSW(46),fill="white",anchor="mm")
d.text((W//2,B-178),"JUEVES 31/12 · 9:00 HS",font=ANTON(96),fill=Y,anchor="mm")
d.text((W//2,B-100),"WHATSAPP GABY 3489 652198",font=OSW(44),fill=Y,anchor="mm")
d.text((W//2,B-42),"CON LA PROFE GABY · MUROS GYM FITNESS · AV. MITRE 926",font=OSW(32),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,"zumba-fin-de-ano-historia.png" if STORY else "zumba-fin-de-ano.png"),quality=95)
