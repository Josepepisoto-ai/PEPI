from PIL import Image, ImageDraw, ImageFont
import os, sys
here=os.path.dirname(os.path.abspath(__file__))
STORY="story" in sys.argv[1:]  # python build_aviso_feriado_8_12_muros.py story -> 1080x1920
W,H=(1080,1920) if STORY else (1080,1350)
S=200 if STORY else 0   # story: push content below the top safe zone
Y=(249,235,30); K=(14,14,14); R=(220,35,40); GR=(28,170,80)
fd=os.path.join(here,"fonts")
ANTON=lambda sz: ImageFont.truetype(os.path.join(fd,"anton-latin-400-normal.woff"),sz)
OSW=lambda sz,w=700: ImageFont.truetype(os.path.join(fd,f"oswald-latin-{w}-normal.woff"),sz)

img=Image.new("RGBA",(W,H),Y+(255,))
d=ImageDraw.Draw(img)
d.polygon([(0,0),(W,0),(W,270+S),(0,330+S)],fill=K)
logo=Image.open(os.path.join(here,"logo-muros.png")).convert("RGBA")
logo.thumbnail((340,190),Image.LANCZOS)
img.alpha_composite(logo,((W-logo.width)//2,40+(240 if STORY else 0)))
d=ImageDraw.Draw(img)
d.text((W//2,400+S),"HORARIOS POR FERIADO",font=ANTON(80),fill=K,anchor="mm")

def day(y,dayname,date,status,color,note):
    # one block per day: date on the left, status badge on the right, note below
    d.rounded_rectangle((60,y,W-60,y+330),radius=26,fill=K)
    d.rounded_rectangle((60,y,80,y+330),radius=8,fill=color)
    d.text((115,y+30),dayname,font=ANTON(62),fill="white")
    d.text((115,y+105),date,font=ANTON(150),fill=Y)
    f=ANTON(74); tw=d.textlength(status,font=f)+70
    d.rounded_rectangle((W-100-tw,y+60,W-100,y+180),radius=60,fill=color)
    d.text((W-100-tw/2,y+120),status,font=f,fill="white",anchor="mm")
    d.text((W-100-tw/2,y+235),note,font=OSW(44),fill="white",anchor="mm")

day(480+S,"LUNES","7/12","ABIERTO",GR,"TODO EL DÍA")
day(840+S,"MARTES","8/12","CERRADO",R,"FERIADO NACIONAL")

d.rectangle((0,1210+S,W,H),fill=K)
d.text((W//2,1252+S),"WHATSAPP 3489 588703",font=OSW(46),fill=Y,anchor="mm")
d.text((W//2,1308+S),"AV. MITRE 926 · CAMPANA",font=OSW(34,500),fill="white",anchor="mm")
img.convert("RGB").save(os.path.join(here,"aviso-feriado-8-12-muros-historia.png" if STORY else "aviso-feriado-8-12-muros.png"),quality=95)
