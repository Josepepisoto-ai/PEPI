"""Muros weekly group-class timetable (landscape, 1600x1132, like the original poster)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import os
here=os.path.dirname(os.path.abspath(__file__))
W,H=1600,1132
Y=(255,234,40); K=(10,10,10); WH=(255,255,255)
F=lambda n,sz: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}.otf",sz)

DAYS=["LUNES","MARTES","MIÉRCOLES","JUEVES","VIERNES","SÁBADO"]
PS="PILATES\nSTRETCHING"
GRID=[  # hour, then one entry per day ("" = no class)
 ("08:00",["FUNCIONAL","ZUMBA","FUNCIONAL","ZUMBA","FUNCIONAL",""]),
 ("09:00",["ZUMBA","FULL BODY","ZUMBA","FULL BODY","FULL BODY","ZUMBA"]),
 ("10:00",["FULL BODY","STRETCHING","FULL BODY","STRETCHING","PILATES MAT","STRETCHING"]),
 ("11:00",[PS,"",PS,"","",""]),
 ("18:00",["PILATES","FUNCIONAL","PILATES","FUNCIONAL","FUNCIONAL",""]),
 ("19:00",["FUNCIONAL","ZUMBA","FUNCIONAL","ZUMBA","FUNCIONAL",""]),
 ("20:00",["FUNCIONAL","INDOOR BIKE","FUNCIONAL","INDOOR BIKE","ZUMBA",""]),
]

# background: black-and-white dance photo (Gaby), dark, like the original poster
bg=Image.open(os.path.join(here,"fotos","gaby-zumba.jpg")).convert("L")
sc=max(W/bg.width,H/bg.height); bg=bg.resize((round(bg.width*sc),round(bg.height*sc)),Image.LANCZOS)
oy=(bg.height-H)//3; bg=bg.crop((0,oy,W,oy+H))
bg=ImageEnhance.Brightness(ImageEnhance.Contrast(bg.filter(ImageFilter.GaussianBlur(3))).enhance(1.2)).enhance(0.32)   # dark enough that the table reads first
img=ImageOps.colorize(bg,(0,0,0),(255,255,255)).convert("RGBA")
d=ImageDraw.Draw(img)
d.polygon([(0,0),(245,0),(45,262),(0,190)],fill=(200,190,40))
d.polygon([(W,H),(W,980),(1485,985),(1570,H)],fill=(200,190,40))

logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA"); logo.thumbnail((200,82),Image.LANCZOS)
img.alpha_composite(logo,((W-logo.width)//2,18))

# table geometry: header row + 7 hour rows
x0,y0,x1=135,113,1445
colw=[160]+[(x1-x0-160)/6]*6
xs=[x0]; [xs.append(xs[-1]+w) for w in colw]
hh=92; rh=(1068-y0-hh)/len(GRID)
ov=Image.new("RGBA",(W,H)); od=ImageDraw.Draw(ov)
od.rectangle((x0,y0,x1,y0+hh),fill=WH)
od.rectangle((x0,y0+hh,xs[1],1068),fill=WH)     # hour column
od.rectangle((x0,y0,x1,1068),outline=WH,width=4)
img=Image.alpha_composite(img,ov); d=ImageDraw.Draw(img)
fh=F("Inter-ExtraBold",28)
d.text(((xs[0]+xs[1])/2,y0+hh/2),"HORARIO",font=fh,fill=K,anchor="mm")
for i,day in enumerate(DAYS): d.text(((xs[i+1]+xs[i+2])/2,y0+hh/2),day,font=fh,fill=K,anchor="mm")
fc=F("Inter-ExtraBold",25); fc2=F("Inter-ExtraBold",21); ft=F("Inter-ExtraBold",32)
for r,(hour,cls) in enumerate(GRID):
    ya=y0+hh+r*rh
    d.text(((xs[0]+xs[1])/2,ya+rh/2),hour,font=ft,fill=K,anchor="mm")
    for c,name in enumerate(cls):
        xa,xb=xs[c+1]+3,xs[c+2]-3
        if not name:
            d.rectangle((xa,ya+3,xb,ya+rh-3),outline=WH,width=2)   # empty slot shows the photo
            continue
        d.rectangle((xa,ya+3,xb,ya+rh-3),fill=Y)
        f=fc2 if "\n" in name else fc
        while "\n" not in name and d.textlength(name,font=f)>xb-xa-14: f=f.font_variant(size=f.size-1)
        d.multiline_text(((xa+xb)/2,ya+rh/2),name,font=f,fill=K,anchor="mm",align="center",spacing=4)
img.convert("RGB").save(os.path.join(here,"grilla-clases-muros.jpg"),quality=95)
