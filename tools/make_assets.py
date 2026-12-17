#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACCENT="#ff7f50"; ACCENT2="#fbbf24"; BG=(33, 16, 12)
TITLE="ARA 1354 — Dance Atelier"; SUB="Rehearsal table & phases"; CARDS=[('SESSIONS', '24'), ('HOURS', '36'), ('BUDGET', '2210')]; HERO="table"
def font(s,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,s) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t=0.0):
    W,H=1200,750; img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H):
        d.line([(0,y),(W,y)],fill=tuple(min(255,int(BG[i]+18*y/H)) for i in range(3)))
    d.ellipse([-180,-220,420,320],fill=hx(ACCENT)+(55,)); d.ellipse([820,420,1360,900],fill=hx(ACCENT2)+(45,))
    d.rounded_rectangle([48,36,600,92],28,fill=(255,255,255,18),outline=(255,255,255,45))
    d.text((72,50),TITLE,font=font(26,True),fill=(245,245,255))
    for i,lab in enumerate(["EN","PT","ES"]):
        x=930+i*72; d.rounded_rectangle([x,36,x+60,92],28,fill=hx(ACCENT) if i==0 else (255,255,255,20))
        d.text((x+16,52),lab,font=font(20,True),fill=(10,10,16) if i==0 else (230,230,245))
    d.text((52,118),SUB,font=font(30,True),fill=(245,245,255))
    d.rounded_rectangle([48,180,700,690],32,fill=(255,255,255,16),outline=(255,255,255,50),width=2)
    if HERO=="barre":
        d.line([(110,330),(640,330)],fill=hx(ACCENT),width=10)
        for x in (140,610): d.line([(x,330),(x,620)],fill=(255,255,255,140),width=6)
        labels=["8 min","12 min","15 min","10 min"]; names=["Opening","Letter","Storm","Dawn"]
        for i in range(4):
            x=150+i*145; y=330-55*math.sin(i*1.4+t*6.28)
            d.ellipse([x-24,y-24,x+24,y+24],fill=hx(ACCENT2) if i%2 else hx(ACCENT),outline=(255,255,255),width=3)
            d.text((x-34,430+i*8),names[i],font=font(22,True),fill=(255,255,255))
            d.text((x-30,462+i*8),labels[i],font=font(20),fill=hx(ACCENT))
        d.text((110,600),"45 min · arc 99.7",font=font(40,True),fill=(255,255,255))
    elif HERO=="drawers":
        names=[("VHS-1987","risk 100"),("DAT-1994","risk 70"),("MP4-2021","risk 0"),("MOV-2019","risk 30"),("FLV-2009","risk 60"),("MP4-2023","risk 0")]
        for i,(a,b) in enumerate(names):
            x=84+(i%2)*300; y=216+(i//2)*150
            d.rounded_rectangle([x,y,x+272,y+126],20,fill=(255,255,255,18),outline=hx(ACCENT)+(200,),width=2)
            off=int(10*math.sin(t*6.28+i)); d.rounded_rectangle([x+96+off,y+18,x+176+off,y+38],10,fill=hx(ACCENT))
            d.text((x+24,y+56),a,font=font(24,True),fill=(255,255,255)); d.text((x+24,y+88),b,font=font(20),fill=hx(ACCENT2))
    elif HERO=="constellation":
        pts=[(150,560),(260,380),(380,500),(470,300),(590,430),(330,250),(540,560),(200,270)]
        links=[(0,1),(1,2),(2,3),(3,4),(1,5),(5,3),(2,6),(7,1),(7,5),(0,7)]
        for a,b in links: d.line([pts[a],pts[b]],fill=hx(ACCENT)+(150,),width=3)
        for i,(x,y) in enumerate(pts):
            r=13+(7 if i==1 else 0)+int(3*math.sin(t*6.28+i))
            d.ellipse([x-r,y-r,x+r,y+r],fill=hx(ACCENT2) if i%2 else hx(ACCENT),outline=(255,255,255),width=3)
        d.text((110,630),"8 dances · 10 links",font=font(36,True),fill=(255,255,255))
    else:
        rows=[("Explore","6 sessions"),("Build","12 sessions"),("Polish","6 sessions")]
        for i,(a,b) in enumerate(rows):
            y=240+i*130; d.rounded_rectangle([90,y,660,y+100],22,fill=(255,255,255,18),outline=hx(ACCENT)+(200,),width=2)
            d.text((120,y+18),a,font=font(28,True),fill=(255,255,255)); d.text((120,y+56),b,font=font(22),fill=hx(ACCENT2))
            wdt=int((180+i*140)*(0.85+0.15*t)); d.rounded_rectangle([400,y+34,400+wdt,y+62],14,fill=hx(ACCENT))
        d.text((110,640),"24 sessions · 36 h",font=font(36,True),fill=(255,255,255))
    for i,(lab,val) in enumerate(CARDS):
        y=180+i*132; d.rounded_rectangle([732,y,1152,y+112],28,fill=(255,255,255,18),outline=(255,255,255,45))
        d.text((762,y+18),lab,font=font(19,True),fill=hx(ACCENT)); d.text((762,y+48),val,font=font(38,True),fill=(255,255,255))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()
