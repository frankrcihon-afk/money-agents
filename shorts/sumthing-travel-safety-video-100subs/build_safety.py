#!/usr/bin/env python3
"""Generate animated safety-demo diagram clips + spec.json for the
SumThing Travel 100-subscriber safety video. Original artwork/script,
modeled only on the structure of airline safety videos."""
import json, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
W, H, FPS, DUR = 1920, 1080, 12, 20
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY = (10, 61, 84); TEAL = (45, 212, 191); ORANGE = (249, 115, 22)
WHITE = (255, 255, 255); LIGHT = (205, 218, 230); RED = (230, 57, 70)
YELLOW = (255, 209, 102); GREEN = (46, 204, 113)

def font(s): return ImageFont.truetype(BOLD, s)
def ease(x): return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, x)))
def base():
    img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):  # gentle vertical gradient
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(8+10*t), int(50+28*t), int(78+34*t)))
    # drifting cloud blobs
    return img, d
def clouds(d, t):
    for i, (cx, cy, s) in enumerate([(250,880,1.0),(1600,900,1.2),(900,960,0.8),(150,520,0.6),(1750,480,0.7)]):
        x = (cx + t*22*(1+i*0.2)) % (W+400) - 200
        for dx, dy, r in [(-90,10,70),(0,-25,95),(95,12,75)]:
            d.ellipse([x+dx*s-r*s, cy+dy*s-r*0.55*s, x+dx*s+r*s, cy+dy*s+r*0.55*s], fill=(255,255,255,34))
def label(d, x, y, text, size=54, fill=WHITE):
    f = font(size); w = d.textlength(text, font=f)
    d.rounded_rectangle([x-w/2-26, y-14, x+w/2+26, y+size+22], 24, fill=(5,20,32,190))
    d.text((x-w/2, y), text, font=f, fill=fill)
def arrow(d, x1, y1, x2, y2, fill=TEAL, width=16):
    d.line([(x1,y1),(x2,y2)], fill=fill, width=width)
    a = math.atan2(y2-y1, x2-x1)
    for da in (2.65, -2.65):
        d.line([(x2,y2),(x2+52*math.cos(a+da), y2+52*math.sin(a+da))], fill=fill, width=width)
def person(d, x, y, s=1.0, lean=0.0, fill=LIGHT):
    """Simple seated figure, side view. lean 0=upright 1=brace."""
    hip = (x, y); sh = (x + lean*190*s, y - (250-lean*105)*s)
    head = (sh[0] + lean*55*s, sh[1] - 78*s)
    d.line([hip, sh], fill=fill, width=int(34*s))                    # torso
    d.ellipse([head[0]-52*s, head[1]-52*s, head[0]+52*s, head[1]+52*s], fill=(255,205,160))
    knee = (x+185*s, y+8*s); foot = (x+185*s, y+215*s)
    d.line([hip, knee, foot], fill=fill, width=int(30*s))            # leg
    hand = (sh[0]+(150-lean*40)*s, sh[1]+(215-lean*30)*s)
    d.line([sh, hand], fill=fill, width=int(26*s))                   # arm
    return head, sh, hip
def seat(d, x, y, s=1.0, recline=0.0):
    top = (x-40*s-recline*120*s, y-430*s)
    d.line([(x, y+40*s), top], fill=TEAL, width=int(52*s))           # seatback
    d.line([(x-30*s, y+40*s), (x+230*s, y+40*s)], fill=TEAL, width=int(46*s))  # cushion
    d.line([(x+30*s, y+60*s), (x+30*s, y+250*s)], fill=LIGHT, width=int(22*s))
    d.line([(x+190*s, y+60*s), (x+190*s, y+250*s)], fill=LIGHT, width=int(22*s))

# ---------- scene painters: fn(d, t01, tsec) ----------
def sc_stow(d, t, ts):
    # overhead bin + under-seat bag
    d.rounded_rectangle([420,470,1180,640],36,outline=LIGHT,width=10)
    d.line([(420,555),(1180,555)],fill=LIGHT,width=6)
    bx = 560 + ease(min(1,t*1.6))*260
    d.rounded_rectangle([bx,492,bx+300,618],28,fill=ORANGE)
    d.line([(bx+90,492),(bx+90,462),(bx+210,462),(bx+210,492)],fill=ORANGE,width=14)
    label(d,800,700,"OVERHEAD BIN",46,TEAL)
    seat(d,1420,640,0.85); 
    d.rounded_rectangle([1330,800,1600,905],24,fill=YELLOW)
    arrow(d,1465,760,1465,795,TEAL,12)
    label(d,1465,935,"UNDER THE SEAT",42,TEAL)

def sc_belt(d, t, ts):
    seat(d,760,640,1.05); head,sh,hip = person(d,800,625,1.05)
    gap = (1-ease(min(1,t*1.5)))*330
    d.line([(hip[0]-260,hip[1]+10),(960-gap,hip[1]+35)],fill=RED,width=34)
    d.line([(hip[0]+330,hip[1]+10),(1050+gap,hip[1]+35)],fill=RED,width=34)
    d.rounded_rectangle([920-gap,600,1005-gap,700],16,fill=(180,190,200))   # buckle
    d.rounded_rectangle([1005+gap,612,1090+gap,688],14,fill=(120,130,140))   # tongue
    if t>0.62:
        for a in range(0,360,45):
            r=58+22*math.sin(ts*6); cx,cy=1005,650
            d.line([(cx+30*math.cos(math.radians(a)),cy+30*math.sin(math.radians(a))),
                    (cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))],fill=YELLOW,width=10)
        label(d,1005,770,"CLICK!",64,YELLOW)
    arrow(d,1330,560,1330,660,TEAL,16); label(d,1420,600,"LOW + TIGHT",52,TEAL)

def sc_upright(d, t, ts):
    rec = 1-ease(min(1,t*1.4))
    seat(d,820,650,1.1,recline=rec); person(d,860,635,1.1,lean=0)
    # tray table in front folding up
    tx,ty=1330,560; ang=rec*1.35
    ex,ey=tx-300*math.cos(ang),ty+300*math.sin(ang)*0.2+ (1-rec)*0
    d.line([(tx,ty),(tx-310*(1-rec)-30*rec,ty+250*rec)],fill=YELLOW,width=30)
    d.rounded_rectangle([1300,470,1370,900],24,outline=LIGHT,width=10)
    if t>0.7: label(d,960,930,"SEAT UP • TRAY UP",56,TEAL)

def sc_phone(d, t, ts):
    d.rounded_rectangle([760,430,1160,940],48,fill=(18,24,32),outline=LIGHT,width=8)
    d.rounded_rectangle([800,500,1120,860],24,fill=(30,90,120))
    on = t>0.45
    # plane glyph
    cx,cy=960,640; col=TEAL if on else (120,130,140)
    d.polygon([(cx-110,cy+40),(cx+130,cy-60),(cx+60,cy+70),(cx-10,cy+30)],fill=col)
    d.polygon([(cx-20,cy+20),(cx-90,cy+110),(cx+10,cy+95)],fill=col)
    label(d,960,760,"AIRPLANE MODE",44,TEAL if on else LIGHT)
    # toggle
    d.rounded_rectangle([860,880,1060,925],22,fill=GREEN if on else (90,100,110))
    kx=890+ease(max(0,min(1,(t-0.35)*3)))*140
    d.ellipse([kx-20,882,kx+20,922],fill=WHITE)
    if on: label(d,960,455,"ON ✓",54,GREEN)

def sc_nosmoke(d, t, ts):
    # cigarette
    d.rounded_rectangle([620,640,1180,700],14,fill=WHITE)
    d.rounded_rectangle([1180,640,1300,700],14,fill=ORANGE)
    for i in range(3):
        x=1240+i*8; pts=[(x+26*math.sin(ts*3+j*0.7+i),600-j*36) for j in range(6)]
        d.line(pts,fill=(200,210,220,200),width=12)
    r=330+14*math.sin(ts*4)
    d.ellipse([960-r,670-r,960+r,670+r],outline=RED,width=34)
    d.line([(960-r*0.71,670-r*0.71),(960+r*0.71,670+r*0.71)],fill=RED,width=34)
    label(d,960,455,"NO SMOKING • NO VAPING",52,RED)

def sc_exits(d, t, ts):
    # top-down cabin
    d.rounded_rectangle([260,520,1660,820],150,outline=LIGHT,width=10)
    d.polygon([(1660,585),(1830,670),(1660,755)],outline=LIGHT,width=10)
    for r in range(6):
        for c in range(2):
            x=430+r*180; y=575+c*120
            d.rounded_rectangle([x,y,x+95,y+70],16,fill=(45,90,115))
    glow = 0.5+0.5*math.sin(ts*5)
    for x in (300,940,1580):
        for y in (500,820):
            d.rounded_rectangle([x-58,y-34,x+58,y+34],14,fill=(int(30+glow*40),int(180+glow*60),90))
            f=font(38); w=d.textlength("EXIT",font=f); d.text((x-w/2,y-22),"EXIT",font=f,fill=WHITE)
    arrow(d,760,670,420,670,YELLOW,16); arrow(d,1160,670,1500,670,YELLOW,16)
    label(d,960,905,"NEAREST EXIT MAY BE BEHIND YOU",50,YELLOW)

def sc_floor(d, t, ts):
    d.polygon([(560,940),(1360,940),(1080,470),(840,470)],fill=(16,34,48))
    for side in (-1,1):
        for i in range(9):
            p=i/8; y=920-p*430; x=960+side*(330-p*210)
            lit = (ts*2.2 - i*0.35) % 3 < 1.6
            col=GREEN if lit else (40,80,70)
            r=20-p*9
            d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],fill=col)
    d.rounded_rectangle([850,400,1070,470],16,fill=GREEN)
    f=font(46); w=d.textlength("EXIT",font=f); d.text((960-w/2,410),"EXIT",font=f,fill=WHITE)
    label(d,960,960,"FOLLOW THE LIGHTS",52,GREEN)

def sc_oxygen(d, t, ts):
    d.rounded_rectangle([520,420,1400,500],24,fill=(30,70,95),outline=LIGHT,width=6)
    drop=ease(min(1,t*1.8)); my=500+drop*55+ (18*math.sin(ts*3) if t>0.55 else 0)
    mx=742+ (14*math.sin(ts*2.4) if t>0.55 else 0)
    d.line([(742,500),(mx,my)],fill=YELLOW,width=8)
    d.polygon([(mx-95,my),(mx+95,my),(mx+55,my+150),(mx-55,my+150)],fill=YELLOW)
    d.ellipse([mx-34,my+52,mx+34,my+120],fill=ORANGE)
    seat(d,700,830,0.8); head,sh,hip=person(d,735,815,0.8)
    # second mask for a child, appears later
    if t>0.55:
        d2=ease(min(1,(t-0.55)*2.6)); my2=500+d2*70
        d.line([(1180,500),(1180,my2)],fill=YELLOW,width=8)
        d.polygon([(1100,my2),(1260,my2),(1225,my2+130),(1135,my2+130)],fill=YELLOW)
        seat(d,1130,845,0.55); person(d,1155,835,0.55)
    label(d,960,945,"YOURS FIRST — THEN HELP OTHERS",50,YELLOW)

def sc_vest(d, t, ts):
    # vest over head figure
    head=(700,600); d.ellipse([head[0]-62,head[1]-62,head[0]+62,head[1]+62],fill=(255,205,160))
    inflate=ease(max(0,min(1,(t-0.55)*2.4)))
    vw=190+inflate*95
    d.rounded_rectangle([700-vw,680,700-28,940],44,fill=YELLOW)
    d.rounded_rectangle([728,680,700+vw,940],44,fill=YELLOW)
    d.line([(700-vw,860),(700+vw,860)],fill=NAVY,width=20)
    for sx in (-1,1):
        tx=700+sx*(70); ty=880+ (30*math.sin(ts*5) if t>0.4 else 0)
        d.line([(tx,825),(tx,ty)],fill=RED,width=12)
        d.ellipse([tx-20,ty,tx+20,ty+40],fill=RED)
    label(d,700,455,"LIFE VEST",56,YELLOW)
    # door with arrow out
    d.rounded_rectangle([1250,470,1560,940],30,outline=LIGHT,width=10)
    d.polygon([(1280,900),(1530,900),(1530,760),(1280,760)],fill=(120,200,230))
    arrow(d,1020,700,1210,700,TEAL,18)
    label(d,1405,960,"INFLATE OUTSIDE",46,TEAL)

def sc_brace(d, t, ts):
    seat(d,760,660,1.1)
    lean=ease(min(1,t*1.5))
    head,sh,hip=person(d,800,645,1.1,lean=lean)
    d.rounded_rectangle([1240,470,1310,900],24,outline=LIGHT,width=10)
    if t>0.65: label(d,960,945,"LEAN FORWARD • HEAD DOWN",54,TEAL)

def sc_card(d, t, ts):
    d.rounded_rectangle([560,470,1360,930],36,fill=(30,70,95))
    lift=ease(min(1,t*1.5))*170
    d.rounded_rectangle([700,520-lift,1220,900-lift],24,fill=WHITE)
    d.rectangle([700,520-lift,1220,610-lift],fill=ORANGE)
    f=font(52); txt="SAFETY CARD"; w=d.textlength(txt,font=f)
    d.text((960-w/2,535-lift),txt,font=f,fill=WHITE)
    for i,(col,lab) in enumerate([(TEAL,"BELT"),(YELLOW,"MASK"),(RED,"EXIT"),(GREEN,"VEST")]):
        x=760+(i%2)*260; y=660-lift+(i//2)*130
        d.rounded_rectangle([x,y,x+200,y+95],18,fill=col)
        f2=font(40); w2=d.textlength(lab,font=f2); d.text((x+100-w2/2,y+26),lab,font=f2,fill=NAVY)
    label(d,960,955,"IN YOUR SEAT POCKET",50,TEAL)

def sc_crew(d, t, ts):
    # call button + crew figure waving
    d.rounded_rectangle([520,500,900,760],36,fill=(30,70,95),outline=LIGHT,width=6)
    d.ellipse([640,560,780,700],fill=YELLOW if (ts%1.6<0.9) else ORANGE)
    f=font(44); d.text((688,608),"♪",font=f,fill=NAVY)
    label(d,710,800,"CALL BUTTON",44,TEAL)
    # crew
    x,y=1280,760; d.ellipse([x-58,y-330,x+58,y-214],fill=(255,205,160))
    d.line([(x,y-210),(x,y+40)],fill=TEAL,width=44)
    d.line([(x,y+40),(x-70,y+220)],fill=NAVY,width=34); d.line([(x,y+40),(x+70,y+220)],fill=NAVY,width=34)
    wave=math.sin(ts*6)*36
    d.line([(x,y-180),(x+150,y-300+wave)],fill=TEAL,width=30)
    d.line([(x,y-180),(x-130,y-40)],fill=TEAL,width=30)
    label(d,1280,455,"YOUR CREW",52,TEAL)

SCENES = {"stow":sc_stow,"belt":sc_belt,"upright":sc_upright,"phone":sc_phone,
          "nosmoke":sc_nosmoke,"exits":sc_exits,"floor":sc_floor,"oxygen":sc_oxygen,
          "vest":sc_vest,"brace":sc_brace,"card":sc_card,"crew":sc_crew}

def render(name):
    out = os.path.join(CLIPS, f"anim-{name}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 100000:
        print("cached", out); return
    p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium",
        "-crf","19","-pix_fmt","yuv420p","-r","24",out], stdin=subprocess.PIPE)
    n = FPS*DUR
    for i in range(n):
        img, d = base(); clouds(d, i/FPS)
        SCENES[name](d, i/n, i/FPS)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait(); print("rendered", out)

if __name__ == "__main__":
    os.makedirs(CLIPS, exist_ok=True)
    for name in SCENES: render(name)
