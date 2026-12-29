"""Cover for the summer class timetable (1600x1132, same size and look as the grid)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import os, math
here=os.path.dirname(os.path.abspath(__file__))
W,H=1600,1132
Y=(255,234,40); YD=(200,190,40); K=(10,10,10); WH=(255,255,255)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

bg=Image.open(os.path.join(here,"fotos","gaby-zumba.jpg")).convert("L")
sc=max(W/bg.width,H/bg.height); bg=bg.resize((round(bg.width*sc),round(bg.height*sc)),Image.LANCZOS)
oy=(bg.height-H)//3; bg=bg.crop((0,oy,W,oy+H))
bg=ImageEnhance.Brightness(ImageEnhance.Contrast(bg).enhance(1.2)).enhance(0.42)
img=ImageOps.colorize(bg,(0,0,0),(255,255,255)).convert("RGBA")
d=ImageDraw.Draw(img)
d.polygon([(0,0),(245,0),(45,262),(0,190)],fill=YD)
d.polygon([(W,H),(W,980),(1485,985),(1570,H)],fill=YD)

# sun behind the title
cx,cy,r=W-330,330,120
sun=Image.new("RGBA",(W,H)); sd=ImageDraw.Draw(sun)
sd.ellipse((cx-r*2.2,cy-r*2.2,cx+r*2.2,cy+r*2.2),fill=Y+(60,))
for i in range(16):
    a=2*math.pi*i/16
    sd.line((cx+math.cos(a)*(r+25),cy+math.sin(a)*(r+25),cx+math.cos(a)*(r+95),cy+math.sin(a)*(r+95)),fill=Y+(255,),width=16)
sd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=Y+(255,))
img=Image.alpha_composite(img,sun.filter(ImageFilter.GaussianBlur(1)))
d=ImageDraw.Draw(img)

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((300,160),Image.LANCZOS)
img.alpha_composite(logo,(130,70)); d=ImageDraw.Draw(img)

d.text((130,330),"HORARIOS",font=ANTON(200),fill=WH)
d.text((130,540),"DE VERANO",font=ANTON(250),fill=Y)
f=OSW(48); t="CLASES GRUPALES · LUNES A SÁBADO"; tw=d.textlength(t,font=f)
d.rectangle((130,860,130+tw+60,940),fill=Y)
d.text((160,900),t,font=f,fill=K,anchor="lm")
d.text((130,1000),"AV. MITRE 926 · CAMPANA · WHATSAPP 3489 588703",font=OSW(34,500),fill=WH)
img.convert("RGB").save(os.path.join(here,"portada-horarios-verano.jpg"),quality=95)
