"""Voice editor, animated reel style section B.
Input: en_raw.wav and fa_raw.wav in the working folder.
Output: en_voice.wav and fa_voice.wav, plus edit_en.json and edit_fa.json.
Rules: cut only long pauses and breaths, NEVER cut or clip a word, short
pauses stay with about 0.25s gaps, speed exactly 1.05x, de-bass clarity EQ
(high-pass 140 Hz, low shelf -10 dB at 200 Hz, mud -5 dB at 350 Hz,
presence +4 dB at 4 kHz, air +2.5 dB at 8 kHz, de-esser, denoise),
loudnorm I=-16 LUFS. After editing, transcribe original and edited voice
word by word and diff them before delivery, every spoken word present.
"""
import subprocess, json, re
def silences(path):
    out = subprocess.run(["ffmpeg","-i",path,"-af","silencedetect=noise=-38dB:d=0.22","-f","null","-"],capture_output=True,text=True).stderr
    ev=[]
    for m in re.finditer(r"silence_(start|end): ([\d.]+)", out):
        ev.append((m.group(1), float(m.group(2))))
    pairs=[]; start=None
    for k,v in ev:
        if k=="start": start=v
        elif start is not None: pairs.append((start,v)); start=None
    return pairs
def dur(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))
for name in ["en","fa"]:
    src=f"{name}_raw.wav"; total=dur(src); sils=silences(src)
    keep=[]; cur=0.0
    for s,e in sils:
        # keep 0.07s of pause
        keep.append((cur, s+0.25)); cur=max(cur, e-0.15)
    keep.append((cur,total))
    keep=[(a,b) for a,b in keep if b-a>0.03]
    # merge overlaps
    merged=[]
    for a,b in keep:
        if merged and a<=merged[-1][1]: merged[-1]=(merged[-1][0],max(merged[-1][1],b))
        else: merged.append((a,b))
    filt=";".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]" for i,(a,b) in enumerate(merged))
    filt+=";"+"".join(f"[a{i}]" for i in range(len(merged)))+f"concat=n={len(merged)}:v=0:a=1,afftdn=nf=-25,highpass=f=140,lowshelf=f=200:g=-10,equalizer=f=350:t=q:w=1:g=-5,equalizer=f=4000:t=q:w=1:g=4,highshelf=f=8000:g=2.5,deesser,atempo=1.05,loudnorm=I=-16:TP=-1.5:LRA=11[out]"
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",filt,"-map","[out]","-ar","48000",f"{name}_voice.wav"],check=True)
    json.dump({"keep":merged,"total":total,"edited":dur(f"{name}_voice.wav")},open(f"edit_{name}.json","w"))
    print(name,"orig",round(total,2),"edited",round(dur(f"{name}_voice.wav"),2),"segments",len(merged))
    print(" silences:",[(round(s,2),round(e,2)) for s,e in sils])
