"""Cover builder, animated reel style section A. Builds variants A, B, C in Persian and English, 1080x1920, dark orange palette. Fonts expected in fonts/ (FedraArabicDisplay-Black.ttf, Kalameh-Bold.ttf, Poppins-ExtraBold.ttf), output PNGs in output/. Approved default is variant C, before and after."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W,H=1080,1920
ORANGE=(255,122,0); YELLOW=(255,210,31); CREAM=(253,246,216); WHITE=(255,255,255)
DARK=(43,20,4); BROWN=(74,36,8); GREY=(230,214,190)
FEDRA="fonts/FedraArabicDisplay-Black.ttf"
KALAMEH="fonts/Kalameh-Bold.ttf"
POPPINS="fonts/Poppins-ExtraBold.ttf"
SANS="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
OUT="output"

def F(p,s): return ImageFont.truetype(p,s)

def bg():
    img=Image.new("RGB",(W,H),(40,17,2)); d=ImageDraw.Draw(img)
    for y in range(H):
        f=y/H
        d.line([(0,y),(W,y)],fill=(int(66-38*f),int(28-16*f),int(4+3*f)))
    for box,fill,blur in [([-350,650,1430,2050],(135,58,4),210),([100,80,980,760],(80,34,2),190)]:
        g=Image.new("RGB",(W,H),(0,0,0)); ImageDraw.Draw(g).ellipse(box,fill=fill)
        img=ImageChops.add(img,g.filter(ImageFilter.GaussianBlur(blur)))
    img=img.convert("RGBA"); d=ImageDraw.Draw(img)
    # reflective floor glow streak
    d.ellipse([90,1420,990,1560],fill=(255,122,0,38))
    img=img.filter(ImageFilter.GaussianBlur(2)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([170,1488,910,1500],6,fill=(255,170,40,190))
    return img

def text_c(d,text,path,target_w,top,fill,max_size=130):
    size=max_size
    while size>24:
        f=F(path,size); bb=d.textbbox((0,0),text,font=f)
        if bb[2]-bb[0]<=target_w: break
        size-=2
    bb=d.textbbox((0,0),text,font=f); w=bb[2]-bb[0]; h=bb[3]-bb[1]
    x=(W-w)/2-bb[0]; d.text((x,top-bb[1]),text,font=f,fill=fill)
    return ( (W-w)/2, top, (W+w)/2, top+h, size)

def text_at(d,text,path,size,cx,cy,fill):
    f=F(path,size); bb=d.textbbox((0,0),text,font=f)
    d.text((cx-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),text,font=f,fill=fill)
    return bb

def shadow(img,box,r=40,alpha=150,dy=22,blur=26):
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle([box[0],box[1]+dy,box[2],box[3]+dy],r,fill=(0,0,0,alpha))
    return Image.alpha_composite(img,sh.filter(ImageFilter.GaussianBlur(blur)))

def phone(img,cx,cy,w=430,h=820,tilt=0,lang="fa",finished=True):
    ph=Image.new("RGBA",(w+80,h+80),(0,0,0,0)); d=ImageDraw.Draw(ph)
    x0,y0=40,40
    d.rounded_rectangle([x0,y0,x0+w,y0+h],58,fill=(18,12,8,255),outline=(255,190,90,255),width=6)
    d.rounded_rectangle([x0+18,y0+18,x0+w-18,y0+h-18],44,fill=(92,38,4,255))
    # inner reel scene: gradient bars, play, timeline
    for i in range(9):
        yy=y0+70+i*52
        d.rounded_rectangle([x0+52,yy,x0+w-52-((i*37)%120),yy+26],13,fill=(255,210,31,90) if i%3 else (253,246,216,120))
    # big play circle
    pcx,pcy=x0+w/2,y0+h*0.46
    d.ellipse([pcx-88,pcy-88,pcx+88,pcy+88],fill=YELLOW+(255,))
    d.polygon([(pcx-30,pcy-48),(pcx-30,pcy+48),(pcx+58,pcy)],fill=DARK+(255,))
    # caption pill inside
    label="ریل آماده شد" if lang=="fa" else "Reel ready"
    path=KALAMEH if lang=="fa" else POPPINS
    d.rounded_rectangle([x0+70,y0+h-215,x0+w-70,y0+h-140],36,fill=(20,10,2,235))
    text_at(d,label,path,44 if lang=="fa" else 38,x0+w/2,y0+h-177,CREAM)
    # timeline with playhead
    ty=y0+h-92
    d.rounded_rectangle([x0+55,ty,x0+w-55,ty+18],9,fill=(255,255,255,70))
    d.rounded_rectangle([x0+55,ty,x0+w-150,ty+18],9,fill=YELLOW+(255,))
    d.ellipse([x0+w-168,ty-11,x0+w-128,ty+29],fill=WHITE+(255,))
    # notch
    d.rounded_rectangle([x0+w/2-70,y0+16,x0+w/2+70,y0+38],11,fill=(18,12,8,255))
    if tilt: ph=ph.rotate(tilt,expand=True,resample=Image.BICUBIC)
    img.alpha_composite(ph,(int(cx-ph.width/2),int(cy-ph.height/2)))
    return img

def folder(d,cx,cy,w=330,h=250,label="",lang="fa",dim=False):
    x0,y0=cx-w/2,cy-h/2
    base=(120,84,40) if dim else (255,178,44)
    front=(150,105,52) if dim else (255,205,64)
    d.rounded_rectangle([x0,y0+38,x0+w,y0+h],34,fill=base+(255,))
    d.rounded_rectangle([x0,y0,x0+w*0.52,y0+78],30,fill=base+(255,))
    # papers peeking
    d.rounded_rectangle([x0+42,y0+18,x0+w-42,y0+120],18,fill=(253,246,216,255))
    d.rounded_rectangle([x0,y0+82,x0+w,y0+h],34,fill=front+(255,))
    d.rounded_rectangle([x0,y0+82,x0+w,y0+112],15,fill=(255,225,120,255))
    if label:
        text_at(d,label,KALAMEH if lang=="fa" else POPPINS,42 if lang=="fa" else 34,cx,cy+52,DARK)

def icon(d,letter,cx,cy,s,fill,letter_fill,rot_box=None):
    d.rounded_rectangle([cx-s/2,cy-s/2,cx+s/2,cy+s/2],int(s*0.24),fill=fill+(255,))
    text_at(d,letter,SANS,int(s*0.58),cx,cy,letter_fill)

def badge(d,cx,cy,text,lang="fa",fill=YELLOW,fg=DARK,size=54,pad=34):
    path=KALAMEH if lang=="fa" else POPPINS
    f=F(path,size); bb=d.textbbox((0,0),text,font=f); w=bb[2]-bb[0]+pad*2; h=bb[3]-bb[1]+34
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],h//2,fill=fill+(255,))
    text_at(d,text,path,size,cx,cy,fg)
    return w,h

def arrow(d,x1,y1,x2,y2,color=YELLOW,width=22):
    d.line([x1,y1,x2,y2],fill=color+(255,),width=width)
    ang=math.atan2(y2-y1,x2-x1)
    for da in (2.65,-2.65):
        d.line([x2,y2,x2+58*math.cos(ang+da),y2+58*math.sin(ang+da)],fill=color+(255,),width=width)

def sparkles(d,pts):
    for x,y,s in pts:
        d.polygon([(x,y-s),(x+s*0.28,y-s*0.28),(x+s,y),(x+s*0.28,y+s*0.28),(x,y+s),(x-s*0.28,y+s*0.28),(x-s,y),(x-s*0.28,y-s*0.28)],fill=YELLOW+(255,))

def header(d,lang,variant):
    if lang=="fa":
        teaser="دیگه به ادیتور پول نده"
        text_c(d,teaser,KALAMEH,760,318,(255,225,170),54)
        b1=text_c(d,"طراحی انیمیشن",FEDRA,880,392,WHITE,150)
        b2=text_c(d,"رایگان با گوگل",FEDRA,880,560,YELLOW,150)
        # underline under رایگان (right side in RTL line)
        d.rounded_rectangle([b2[2]-430,724,b2[2]-10,740],8,fill=ORANGE)
        text_c(d,"گوگل کلود رو ناکار کرد",KALAMEH,820,766,CREAM,62)
    else:
        text_c(d,"Stop paying an editor",POPPINS,760,322,(255,225,170),46)
        b1=text_c(d,"Free Animated",POPPINS,900,392,WHITE,118)
        b2=text_c(d,"Design with Google",POPPINS,920,528,YELLOW,104)
        d.rounded_rectangle([b2[0]+8,662,b2[0]+300,678],8,fill=ORANGE)
        text_c(d,"Google Just Knocked Out Claude",POPPINS,900,700,CREAM,50)

def proof(d,lang):
    if lang=="fa":
        badge(d,540,1568,"صفر تومن، فقط ۴ قدم","fa",YELLOW,DARK,58,44)
    else:
        badge(d,540,1568,"$0, only 4 steps","en",YELLOW,DARK,54,44)

def variant_a(lang):
    # folder transforms into finished reel on phone, G pushes C aside
    img=bg(); d=ImageDraw.Draw(img); header(d,lang,"a")
    img=shadow(img,[330,880,760,1460],60); d=ImageDraw.Draw(img)
    folder(d,255,1180,320,240,"ویدیوهای خام" if lang=="fa" else "raw clips",lang)
    img=phone(img,700,1175,400,600,tilt=-4,lang=lang); d=ImageDraw.Draw(img)
    arrow(d,425,1110,545,1110)
    icon(d,"G",905,905,150,WHITE,(66,133,244))
    icon(d,"C",150,905,120,(217,119,87),WHITE)
    # knock lines near C
    for ang in (-40,0,40):
        a=math.radians(180+ang)
        d.line([150+85*math.cos(a),905+85*math.sin(a),150+125*math.cos(a),905+125*math.sin(a)],fill=YELLOW,width=10)
    sparkles(d,[(905,1120,34),(845,1330,26),(480,985,24)])
    proof(d,lang); return img

def variant_b(lang):
    # editor price tag crossed out, $0 stamp, phone center big
    img=bg(); d=ImageDraw.Draw(img); header(d,lang,"b")
    img=shadow(img,[320,860,770,1480],60); d=ImageDraw.Draw(img)
    img=phone(img,545,1170,430,630,tilt=3,lang=lang); d=ImageDraw.Draw(img)
    # price tag left, crossed
    tag=Image.new("RGBA",(360,240),(0,0,0,0)); td=ImageDraw.Draw(tag)
    td.rounded_rectangle([10,40,350,210],36,fill=CREAM+(255,))
    td.ellipse([38,92,78,132],fill=(92,38,4,255))
    text_at(td,"ادیتور" if lang=="fa" else "EDITOR",KALAMEH if lang=="fa" else POPPINS,58 if lang=="fa" else 52,205,112,DARK)
    text_at(td,"پول؟" if lang=="fa" else "paid?",KALAMEH if lang=="fa" else POPPINS,48 if lang=="fa" else 44,205,168,(140,80,20))
    td.line([30,205,335,48],fill=(190,70,10,255),width=16)
    tag=tag.rotate(14,expand=True,resample=Image.BICUBIC)
    img.alpha_composite(tag,(10,905)); d=ImageDraw.Draw(img)
    # zero stamp right
    d.ellipse([770,1010,1010,1250],fill=YELLOW,outline=WHITE,width=8)
    text_at(d,"صفر" if lang=="fa" else "$0",FEDRA if lang=="fa" else POPPINS,86 if lang=="fa" else 96,890,1115,DARK)
    text_at(d,"تومن" if lang=="fa" else "free",KALAMEH if lang=="fa" else POPPINS,50 if lang=="fa" else 44,890,1195,DARK)
    icon(d,"G",890,900,140,WHITE,(66,133,244))
    sparkles(d,[(180,1320,30),(920,1360,26)])
    proof(d,lang); return img

def variant_c(lang):
    # before dull folder left, after glowing phone right, Google badge on arrow
    img=bg(); d=ImageDraw.Draw(img); header(d,lang,"c")
    # before card
    d.rounded_rectangle([70,930,470,1400],44,fill=(58,34,16,235),outline=(150,100,50,255),width=4)
    text_at(d,"قبل" if lang=="fa" else "BEFORE",KALAMEH if lang=="fa" else POPPINS,52 if lang=="fa" else 44,270,1005,(210,180,140))
    folder(d,270,1195,300,225,"",lang,dim=True)
    text_at(d,"فقط چند تا فایل" if lang=="fa" else "just loose files",KALAMEH if lang=="fa" else POPPINS,40 if lang=="fa" else 32,270,1345,(210,180,140))
    arrow(d,492,1165,600,1165)
    icon(d,"G",545,1045,128,WHITE,(66,133,244))
    img=shadow(img,[610,880,1010,1460],55); d=ImageDraw.Draw(img)
    img=phone(img,810,1170,360,580,tilt=-3,lang=lang); d=ImageDraw.Draw(img)
    badge(d,810,872,"بعد" if lang=="fa" else "AFTER",lang,YELLOW,DARK,48,36)
    sparkles(d,[(640,1330,28),(975,980,30),(600,950,22)])
    proof(d,lang); return img

for lang in ("fa","en"):
    for name,fn in [("a",variant_a),("b",variant_b),("c",variant_c)]:
        img=fn(lang).convert("RGB")
        p=os.path.join(OUT,f"cover-antigravity-{lang}-v2-{name}.png")
        img.save(p); print(p,img.size)
        # grid crop check file
        img.crop((0,285,1080,1635)).save(f"/tmp/grid-{lang}-{name}.png")
print("done")
