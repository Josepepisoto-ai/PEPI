"""Educational posts (JS Personal Trainer) from landscape photos.
python build_edu_landscape.py -> curl-barra-arriba-post.png, remo-sentado-post.png"""
from PIL import Image, ImageDraw, ImageFont
import os
here=os.path.dirname(os.path.abspath(__file__))
W,H,DY=1080,1350,200
Y=(255,196,0); G=(214,170,72); K=(15,15,15)
F=lambda n,sz: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}.otf",sz)
BLACK=F("Inter-Black",84) if os.path.exists("/usr/share/fonts/opentype/inter/Inter-Black.otf") else F("Inter-ExtraBold",84)

def build(photo,cx,title,sub,marks,tips,footer,out):
    src=Image.open(os.path.join(here,"fotos",photo)).convert("RGB")
    s=(H-DY)/src.height
    big=src.resize((round(src.width*s),H-DY),Image.LANCZOS)
    ox=min(max(0,round(cx*s)-W//2),big.width-W)   # crop centred on the athlete
    img=Image.new("RGB",(W,H),(10,10,12)); img.paste(big.crop((ox,0,ox+W,H-DY)),(0,DY))
    P=lambda x,y:(round(x*s)-ox,round(y*s)+DY)
    ov=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(ov)
    for y in range(H):
        a=255 if y<235 else int(255*(1-(y-235)/110)**1.5) if y<345 else 0
        if y>820: a=max(a,int(248*min(1,(y-820)/200)))
        d.line([(0,y),(W,y)],fill=(10,10,12,a))
    img=Image.alpha_composite(img.convert("RGBA"),ov); d=ImageDraw.Draw(img)
    d.rounded_rectangle((60,52,330,96),radius=22,fill=Y)
    d.text((195,74),"TÉCNICA CORRECTA",font=F("Inter-ExtraBold",24),fill=K,anchor="mm")
    f=BLACK; sz=84
    while d.textlength(title,font=f)>760: sz-=2; f=f.font_variant(size=sz)
    d.text((60,112+(84-sz)//2),title,font=f,fill="white")
    d.text((62,222),sub,font=F("Inter-SemiBold",33),fill=(235,235,235))
    for n,(x,y) in [(n,P(*xy)) for n,xy in marks]:
        r=30
        d.ellipse((x-r-5,y-r-5,x+r+5,y+r+5),fill=K); d.ellipse((x-r,y-r,x+r,y+r),fill=Y)
        d.text((x,y+1),str(n),font=F("Inter-ExtraBold",34),fill=K,anchor="mm")
    for i,(t,sb) in enumerate(tips):
        x=60+(i%2)*500; y=1000+(i//2)*130
        d.rounded_rectangle((x,y,x+56,y+56),radius=14,fill=Y)
        d.text((x+28,y+29),str(i+1),font=F("Inter-ExtraBold",32),fill=K,anchor="mm")
        d.text((x+74,y-2),t,font=F("Inter-ExtraBold",36),fill="white")
        fs=F("Inter-Medium",26); lines=[""]
        for w in sb.split():
            tt=(lines[-1]+" "+w).strip()
            if d.textlength(tt,font=fs)>370: lines.append(w)
            else: lines[-1]=tt
        for j,l in enumerate(lines): d.text((x+74,y+48+j*34),l,font=fs,fill=(205,205,205))
    d.line((60,1268,W-60,1268),fill=(70,70,70),width=2)
    d.text((60,1290),footer,font=F("Inter-SemiBold",28),fill=(230,230,230))
    fh=F("Inter-ExtraBold",28); hd="@pf_jose_pepi_soto"; hx=W-60-d.textlength(hd,font=fh)
    d.text((W-60,1290),hd,font=fh,fill=G,anchor="ra")
    ix=hx-46; iy=1290  # Instagram glyph
    d.rounded_rectangle((ix,iy,ix+34,iy+34),radius=10,outline=G,width=3)
    d.ellipse((ix+9,iy+9,ix+25,iy+25),outline=G,width=3); d.ellipse((ix+24,iy+5,ix+29,iy+10),fill=G)
    logo=Image.open(os.path.join(here,"logo-js.png")).convert("RGBA"); logo.thumbnail((190,190),Image.LANCZOS)
    img.alpha_composite(logo,(W-45-logo.width,22))
    img.convert("RGB").save(os.path.join(here,out),quality=95)

build("curl-barra-lateral.jpg",640,"CURL CON BARRA","Arriba del todo: 4 detalles que suman",
      [(1,(585,300)),(2,(575,430)),(3,(640,520)),(4,(720,350))],
      [("Hombros abajo","Atrás y lejos de las orejas."),
       ("Pecho arriba","Torso derecho, sin encorvarte."),
       ("Core firme","Glúteos apretados, sin hamacarte."),
       ("Pausa y bajá lento","1 segundo arriba, 3 de bajada.")],
      "Guardalo para tu próximo día de brazos","curl-barra-arriba-post.png")
build("remo-sentado-polea.jpg",1000,"REMO SENTADO EN POLEA","4 claves para una espalda fuerte",
      [(1,(1060,400)),(2,(1120,490)),(3,(1180,320)),(4,(1050,570))],
      [("Pecho arriba","Espalda neutra, sin redondearla."),
       ("Codos atrás","Pegados al cuerpo, tirá con los codos."),
       ("Juntá los omóplatos","Apretá atrás 1 segundo."),
       ("Torso quieto","Sin balancearte para tirar más peso.")],
      "Guardalo para tu próximo día de espalda","remo-sentado-post.png")
print("ok")
