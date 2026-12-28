"""English video builder, animated reel style section C. PIL frame renderer plus ffmpeg mux, 1080x1920 30fps. Expects captures/ screenshots, fonts/Poppins-ExtraBold.ttf, en_voice.wav edited voice and words_en.json timings in the working folder."""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import arabic_reshaper
from bidi.algorithm import get_display

W,H,FPS=1080,1920,30
CAP="captures/"
ORANGE=(255,122,0); YELLOW=(255,210,31); CREAM=(253,246,216); GREY=(238,214,178); WHITE=(255,255,255)
SANS="fonts/Poppins-ExtraBold.ttf"
SANSR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
VAZ="fonts/Vazirmatn-ExtraBold.ttf"
VAZR="fonts/Vazirmatn-Bold.ttf"
def font(p,s): return ImageFont.truetype(p,s)
def fa(t): return t  # PIL raqm shapes RTL correctly
def ease(x): x=max(0,min(1,x)); return max(0.0,1+2.7*(x-1)**3+1.7*(x-1)**2)  # easeOutBack-ish
def clamp(x): return max(0,min(1,x))

# background
# Diba palette: dark orange background, deep burnt orange gradient with warm glow
bg=Image.new("RGB",(W,H),(43,18,2))
bd=ImageDraw.Draw(bg)
for yy in range(H):
    f=yy/H
    bd.line([(0,yy),(W,yy)],fill=(int(58-30*f),int(24-12*f),int(3+2*f)))
glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
gd.ellipse([-300,700,1380,2000],fill=(120,52,4)); glow=glow.filter(ImageFilter.GaussianBlur(200))
glow2=Image.new("RGB",(W,H),(0,0,0)); gd2=ImageDraw.Draw(glow2)
gd2.ellipse([150,150,930,800],fill=(70,30,2)); glow2=glow2.filter(ImageFilter.GaussianBlur(180))
from PIL import ImageChops
BG=ImageChops.add(ImageChops.add(bg,glow),glow2)

def window_card(img_path,w,h,crop_top=0.0):
    im=Image.open(img_path).convert("RGB")
    # crop to aspect w/h from top area
    tw,th=im.size; target=w/h
    ch=int(tw/target)
    y0=int(th*crop_top); y0=min(y0,max(0,th-ch))
    im=im.crop((0,y0,tw,y0+ch)).resize((w,h),Image.LANCZOS)
    card=Image.new("RGBA",(w,h+54),(0,0,0,0)); d=ImageDraw.Draw(card)
    d.rounded_rectangle([0,0,w,h+54],26,fill=(52,28,10,255))
    for i,c in enumerate([(255,95,86),(255,189,46),(39,201,63)]):
        d.ellipse([24+i*40,17,44+i*40,37],fill=c)
    mask=Image.new("L",(w,h),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,w,h],18,fill=255)
    card.paste(im,(0,54),mask)
    return card

def folder_card(label,w=430,h=300,fa_label=False):
    card=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(card)
    d.rounded_rectangle([0,0,w,h],30,fill=(56,30,11,255),outline=(150,84,30,255),width=2)
    # folder icon
    fx,fy=w//2-95,55
    d.rounded_rectangle([fx,fy+22,fx+190,fy+130],18,fill=YELLOW)
    d.rounded_rectangle([fx,fy,fx+85,fy+40],14,fill=(255,190,20))
    d.rounded_rectangle([fx,fy+22,fx+190,fy+58],14,fill=(255,225,90))
    t=fa(label) if fa_label else label
    sz=44
    while sz>24:
        f=font(VAZR if fa_label else SANS,sz)
        if d.textlength(t,font=f)<=w-56: break
        sz-=2
    tw=d.textlength(t,font=f); d.text(((w-tw)/2,h-88),t,font=f,fill=CREAM)
    return card

def thumb(w=250,h=445,seed=0):
    cols=[(255,122,0),(40,90,200),(150,60,200),(20,160,120)]
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w,h],24,fill=(48,25,9,255),outline=(160,92,34,255),width=2)
    d.rounded_rectangle([18,60,w-18,190],16,fill=cols[seed%4])
    d.rounded_rectangle([18,215,w-60,240],8,fill=(200,200,210))
    d.rounded_rectangle([18,258,w-100,283],8,fill=(140,140,155))
    cx,cy=w//2,h-95
    d.ellipse([cx-42,cy-42,cx+42,cy+42],fill=YELLOW)
    d.polygon([(cx-14,cy-20),(cx-14,cy+20),(cx+22,cy)],fill=(20,20,20))
    return im

def paste_pop(base,card,cx,cy,scale,angle=0,alpha=255):
    if scale<=0.01: return
    nw,nh=max(2,int(card.width*scale)),max(2,int(card.height*scale))
    c=card.resize((nw,nh),Image.LANCZOS)
    if angle: c=c.rotate(angle,expand=True,resample=Image.BICUBIC)
    if alpha<255:
        a=c.split()[3].point(lambda v:int(v*alpha/255)); c.putalpha(a)
    # shadow
    sh=Image.new("RGBA",c.size,(0,0,0,0)); sh.putalpha(c.split()[3].point(lambda v:int(v*0.55)))
    sh=sh.filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(sh,(int(cx-c.width/2),int(cy-c.height/2)+26))
    base.alpha_composite(c,(int(cx-c.width/2),int(cy-c.height/2)))

CARDS={
 "antigravity":window_card(CAP+"antigravity.png",800,980,0.02),
 "hyperframes":window_card(CAP+"hyperframes.png",800,980,0.0),
 "ffmpeg":window_card(CAP+"ffmpeg.png",800,980,0.0),
 "whisper":window_card(CAP+"whisper.png",800,980,0.0),
 "edgetts":window_card(CAP+"edgetts.png",800,980,0.0),
}
FOLDERS_EN=[folder_card("raw videos"),folder_card("style reference"),folder_card("export")]
FOLDERS_FA=[folder_card("raw videos"),folder_card("style reference"),folder_card("export")]
THUMBS=[thumb(seed=i) for i in range(3)]

def icon_google(s=230):
    im=Image.new("RGBA",(s,s),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,s,s],52,fill=(255,255,255,255))
    f=font(SANS,int(s*0.62)); t="G"; tw=d.textlength(t,font=f)
    d.text(((s-tw)/2,s*0.08),t,font=f,fill=(66,133,244))
    return im
def icon_claude(s=230):
    im=Image.new("RGBA",(s,s),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,s,s],52,fill=(217,119,87,255))
    f=font(SANS,int(s*0.55)); t="C"; tw=d.textlength(t,font=f)
    d.text(((s-tw)/2,s*0.12),t,font=f,fill=WHITE)
    return im
GICON=icon_google(); CICON=icon_claude()

SCRIPTS={
"en":"Google just knocked out Claude. Now I build my animated reel for free in four steps. Step 1. I open Google Antigravity and create one project folder for my reel with three subfolders inside: my raw clips, my style references, and my final exports. Step 2. I add four free tools. HyperFrames builds the animations, FFmpeg cuts the video, Whisper writes the captions, and Edge TTS creates the voice. I just ask once and everything gets installed. Step 3. I drop two or three viral reel videos into the reference folder. It learns their transitions, animations and sound, then saves that style as a rule for every reel I make. Step 4. The reel comes out ready. Comment Reel and I will send you my exact setup.",
"fa":"گوگل زد کلود رو ناکار کرد. حالا ریل انیمیشنی رو رایگان میسازم توی چهار قدم. قدم یک. توی Google Antigravity یه پوشه برای ریلم میسازم با سه تا پوشه داخلش: ویدیوهای خامم، رفرنس سبکم و خروجی نهاییم. قدم دو. چهار ابزار رایگان رو اضافه میکنم. HyperFrames انیمیشن رو میسازه، FFmpeg ویدیو رو میبره، Whisper زیرنویس رو مینویسه و Edge TTS صدا رو میسازه. فقط یک بار میگم و همه نصب میشن. قدم سه. دو سه تا ریل وایرال میندازم توی پوشه رفرنس. ترنزیشن و انیمیشن و صدا رو یاد میگیره و اون سبک رو برای هر ریلی که میسازم ذخیره میکنه. قدم چهار. صدای ضبط شده ام رو با یک پرامپت میفرستم، رندر رو میزنم و ریلم آماده میاد بیرون. کلمه Reel رو کامنت کن تا ستاپ دقیقم رو برات بفرستم."
}
TITLES={
"en":[("Google knocked out","Claude"),("animated reel","for free"),("Google","Antigravity"),("four free","tools"),("viral reel","references"),("press","render"),("Comment","Reel")],
"fa":[("گوگل زد کلود رو","ناکار کرد"),("ریل انیمیشنی","رایگان"),("پوشه","پروژه"),("چهار ابزار","رایگان"),("ریلهای","وایرال"),("رندر رو","بزن"),("کامنت کن","Reel")],
}
# scene start = script word index where scene begins
SCENE_WORDS={"en":[0,5,16,44,77,110,117],"fa":[0,6,15,37,71,101,120]}

def word_times(lang):
    words=json.load(open(f"words_{lang}.json")); edit=json.load(open(f"edit_{lang}.json"))
    keep=edit["keep"]
    def map_t(t):
        acc=0.0
        for a,b in keep:
            if t<a: return (acc)/1.05
            if t<=b: return (acc+(t-a))/1.05
            acc+=b-a
        return acc/1.05
    script=SCRIPTS[lang].replace(":","").replace(",","").replace(".","").split()
    n=len(script); m=len(words)
    times=[]
    for i in range(n):
        j=min(m-1,int(i*m/n)); times.append(map_t(words[j]["start"]))
    # monotonic
    for i in range(1,n): times[i]=max(times[i],times[i-1]+0.05)
    return script,times,edit["edited"]

def draw_title(d,lang,scene,prog):
    light,bold=TITLES[lang][scene]
    is_fa=lang=="fa"
    size=92
    while size>40:
        fl=font(VAZR if is_fa else SANSR,size); fb=font(VAZ if is_fa else SANS,size)
        tl=fa(light) if is_fa else light; tb=fa(bold) if (is_fa and not bold.isascii()) else bold
        total=d.textlength(tl,font=fl)+26+d.textlength(tb,font=fb)
        if total<=980: break
        size-=6
    x=(W-total)/2; y=285-int((1-clamp(prog*2))*30)
    if is_fa:
        # RTL: light phrase read first on the right, bold key word on the left
        xb=(W-total)/2
        d.text((xb,y),tb,font=fb,fill=WHITE)
        d.text((W-(W-total)/2-d.textlength(tl,font=fl),y),tl,font=fl,fill=GREY)
        ux,uw=xb,d.textlength(tb,font=fb)
    else:
        d.text((x,y),tl,font=fl,fill=GREY)
        xb=x+d.textlength(tl,font=fl)+26
        d.text((xb,y),tb,font=fb,fill=WHITE)
        ux,uw=xb,d.textlength(tb,font=fb)
    d.rounded_rectangle([ux,y+size+22,ux+uw*clamp(prog*1.6),y+size+34],6,fill=ORANGE)

def draw_captions(d,lang,script,times,t):
    idx=0
    for i,wt in enumerate(times):
        if wt<=t: idx=i
    chunk_start=(idx//4)*4; chunk=script[chunk_start:chunk_start+4]
    is_fa=lang=="fa"; f=font(VAZ if is_fa else SANS,58)
    widths=[]
    for w in chunk:
        disp=fa(w) if (is_fa and not any(c.isascii() and c.isalpha() for c in w)) else w
        widths.append((disp,d.textlength(disp,font=f)))
    total=sum(w for _,w in widths)+26*(len(chunk)-1)
    while total>980:
        f=font(VAZ if is_fa else SANS,f.size-4)
        widths=[(disp,d.textlength(disp,font=f)) for disp,_ in widths]
        total=sum(w for _,w in widths)+26*(len(chunk)-1)
    y=475
    if is_fa:
        x=(W+total)/2
        for k,(disp,wd) in enumerate(widths):
            x-=wd
            col=YELLOW if chunk_start+k==idx else WHITE
            d.text((x,y),disp,font=f,fill=col,stroke_width=2,stroke_fill=(0,0,0))
            x-=26
    else:
        x=(W-total)/2
        for k,(disp,wd) in enumerate(widths):
            col=YELLOW if chunk_start+k==idx else WHITE
            d.text((x,y),disp,font=f,fill=col,stroke_width=2,stroke_fill=(0,0,0))
            x+=wd+26

def draw_badge(d,num,prog):
    s=int(150*ease(prog))
    if s<44: return
    x,y=880,640
    d.rounded_rectangle([x-s//2,y-s//2,x+s//2,y+s//2],34,fill=(56,30,11),outline=(160,92,34),width=2)
    f=font(SANS,int(s*0.52)); tw=d.textlength(str(num),font=f)
    d.text((x-tw/2,y-s*0.36),str(num),font=f,fill=WHITE)
    d.rounded_rectangle([x-s*0.28,y+s*0.30,x+s*0.28,y+s*0.30+10],5,fill=YELLOW)

def scene_of(lang,script,t,times):
    starts=[times[i] for i in SCENE_WORDS[lang]]
    if lang=="en":
        # actual spoken "Step 4" / "Comment" times in edited voice
        starts[5]=45.04; starts[6]=46.76
    sc=0
    for i,s in enumerate(starts):
        if t>=s: sc=i
    return sc,starts

def render(lang,out,start_t=0.0):
    script,times,dur=word_times(lang)
    total=dur+0.7
    proc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{lang}_voice.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium","-c:a","aac","-b:a","160k","-shortest",out],stdin=subprocess.PIPE)
    folders=FOLDERS_FA if lang=="fa" else FOLDERS_EN
    for fr in range(int(start_t*FPS),int(total*FPS)):
        t=fr/FPS
        img=BG.convert("RGBA")
        sc,starts=scene_of(lang,script,t,times)
        st=starts[sc]; lt=t-st
        # visuals
        if sc==0:
            p=clamp(lt/0.55); gx=300+220*ease(p); cx=780-60*ease(p)+ (260*clamp((lt-0.55)/0.4)**2)
            cy=1120-160*clamp((lt-0.55)/0.4)
            paste_pop(img,CARDS["antigravity"],500,1250,0.92*ease(clamp(lt/0.5)),angle=-1.2)
            paste_pop(img,GICON,gx,980,ease(p))
            paste_pop(img,CICON,cx,cy,ease(p),angle=-18*clamp((lt-0.55)/0.4))
            if 0.5<lt<0.95:
                d=ImageDraw.Draw(img)
                for ang in range(0,360,45):
                    r1,r2=90,150; a=math.radians(ang)
                    d.line([640+r1*math.cos(a),980+r1*math.sin(a),640+r2*math.cos(a),980+r2*math.sin(a)],fill=YELLOW,width=10)
        elif sc==1:
            paste_pop(img,CARDS["antigravity"],470,1220,0.95*ease(clamp(lt/0.5)),angle=-1.2)
            for i,fc in enumerate(folders):
                paste_pop(img,fc,265+i*275,1620,0.53*ease(clamp((lt-0.25-i*0.22)/0.45)),angle=(i-1)*2)
        elif sc==2:
            paste_pop(img,CARDS["antigravity"],470,1200,0.95*ease(clamp(lt/0.5)),angle=-1.2)
            for i,fc in enumerate(folders):
                paste_pop(img,fc,270+i*270,1580,0.70*ease(clamp((lt-0.5-i*0.55)/0.45)),angle=(i-1)*2.5)
        elif sc==3:
            tools=["hyperframes","ffmpeg","whisper","edgetts"]
            seg=(starts[4]-starts[3])/4 if len(starts)>4 else 3
            k=min(3,int(lt/seg)); local=lt-k*seg
            paste_pop(img,CARDS[tools[k]],500,1240,0.98*ease(clamp(local/0.45)),angle=-1.2)
            d=ImageDraw.Draw(img)
            # check badge
            cx,cy=855,760; r=int(58*ease(clamp((local-0.35)/0.35)))
            if r>8:
                d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=YELLOW)
                d.line([cx-r*0.45,cy,cx-r*0.1,cy+r*0.4],fill=(20,20,20),width=13)
                d.line([cx-r*0.1,cy+r*0.4,cx+r*0.5,cy-r*0.42],fill=(20,20,20),width=13)
        elif sc==4:
            pulse=1+0.018*math.sin(lt*3.2)
            paste_pop(img,folders[1],540,1400+8*math.sin(lt*2.4),1.55*ease(clamp(lt/0.5))*pulse)
            for i,th in enumerate(THUMBS):
                p=clamp((lt-0.4-i*0.7)/0.65)
                bob=14*math.sin(lt*3.4+i*1.7)*clamp((lt-2.2)/0.6)
                y=760+430*ease(p)+bob; x=300+i*240+6*math.sin(lt*2.6+i)
                paste_pop(img,th,x,y,0.72*(1+0.03*math.sin(lt*3.4+i*1.7)*clamp((lt-2.2)/0.6)),angle=(i-1)*4+1.5*math.sin(lt*2.8+i),alpha=int(255*(1-0.55*clamp((p-0.8)/0.2))))
        elif sc==5:
            sdur=max(1.2,starts[6]-starts[5]); q=clamp(lt/sdur)
            d=ImageDraw.Draw(img)
            # prompt card slides in from left, keeps gentle bob
            pcx=330-560*(1-ease(clamp(lt/0.45))); pcy=880+10*math.sin(lt*3.0)
            card=Image.new("RGBA",(430,240),(0,0,0,0)); cd=ImageDraw.Draw(card)
            cd.rounded_rectangle([0,0,430,240],28,fill=(56,30,11,255),outline=(160,92,34,255),width=2)
            cd.rounded_rectangle([34,34,150,66],10,fill=ORANGE)
            for r,wfrac in enumerate([0.82,0.64,0.74]):
                cd.rounded_rectangle([34,96+r*42,34+362*wfrac,96+r*42+22],11,fill=(190,190,202,255) if r<2 else YELLOW)
            paste_pop(img,card,pcx,pcy,1.0,angle=-2)
            # voice waveform animating continuously, right side
            wcx,wcy=760,880
            for i in range(9):
                bh=46+86*abs(math.sin(lt*7.0+i*0.9))*(0.45+0.55*clamp(lt/0.3))
                bx=wcx-128+i*32
                col=YELLOW if i%3==1 else ORANGE
                d.rounded_rectangle([bx-9,wcy-bh/2,bx+9,wcy+bh/2],9,fill=col)
            # export folder pulses at bottom
            paste_pop(img,folders[2],540,1560+8*math.sin(lt*2.8),1.28*ease(clamp(lt/0.45))*(1+0.02*math.sin(lt*3.6)))
            # finished reel pops out mid-step and bobs, sparkles around it
            tp=ease(clamp((q-0.42)/0.30))
            if tp>0.02:
                ty=1120-90*tp+12*math.sin(lt*3.8)
                paste_pop(img,THUMBS[0],540,ty,0.88*tp,angle=-2+2*math.sin(lt*3.2))
                for ang in range(0,360,60):
                    a=math.radians(ang+lt*55); rr=205+22*math.sin(lt*5+ang)
                    sx,sy=540+rr*math.cos(a),ty+rr*0.82*math.sin(a)
                    sr=7+4*math.sin(lt*6+ang)
                    d.ellipse([sx-sr,sy-sr,sx+sr,sy+sr],fill=YELLOW)
            # render progress fills across whole step
            bw=680; p=clamp((q-0.06)/0.82)
            d.rounded_rectangle([(W-bw)/2,1332,(W+bw)/2,1368],18,fill=(84,44,16))
            if p>0.01: d.rounded_rectangle([(W-bw)/2,1332,(W-bw)/2+bw*p,1368],18,fill=ORANGE)
            pct=f"{int(p*100)}%"; pf=font(SANS,44); ptw=d.textlength(pct,font=pf)
            d.text(((W-ptw)/2,1384),pct,font=pf,fill=CREAM)
            # check badge pops when render completes
            cr=int(54*ease(clamp((q-0.86)/0.12)))
            if cr>8:
                cx,cy=838,1120
                d.ellipse([cx-cr,cy-cr,cx+cr,cy+cr],fill=YELLOW)
                d.line([cx-cr*0.45,cy,cx-cr*0.1,cy+cr*0.4],fill=(20,20,20),width=13)
                d.line([cx-cr*0.1,cy+cr*0.4,cx+cr*0.5,cy-cr*0.42],fill=(20,20,20),width=13)
        else:
            paste_pop(img,CARDS["antigravity"],500,1250,0.92*ease(clamp(lt/0.5)),angle=-1.2)
            paste_pop(img,GICON,540,980,ease(clamp(lt/0.5)))
            d=ImageDraw.Draw(img)
            label='Comment "Reel"' if lang=="en" else fa("کلمه Reel رو کامنت کن")
            f=font(SANS if lang=="en" else VAZ,54); tw=d.textlength(label,font=f)
            pw=tw+90; s=ease(clamp((lt-0.3)/0.45))
            if s>0.55:
                d.rounded_rectangle([(W-pw*s)/2,1500,(W+pw*s)/2,1500+104*s],int(48*s),fill=ORANGE)
                if s>0.8: d.text(((W-tw)/2,1522),label,font=f,fill=WHITE)
        d=ImageDraw.Draw(img)
        draw_title(d,lang,sc,clamp(lt/0.6))
        draw_captions(d,lang,script,times,min(t,dur-0.01))
        if 2<=sc<=5: draw_badge(d,sc-1,clamp(lt/0.45))
        proc.stdin.write(img.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()
    print(out,"done",round(total,2))

if __name__=="__main__":
    lang=sys.argv[1]; out=sys.argv[2]
    render(lang,out,float(sys.argv[3]) if len(sys.argv)>3 else 0.0)
