"""Whisper word timings for caption sync and voice verification. Reads en_raw.wav and fa_raw.wav, writes words_en.json and words_fa.json. Run on the original recording and on the edited voice, then diff word by word, every spoken word must be present in the edit."""
from faster_whisper import WhisperModel
import json, wave
import numpy as np
def load(p):
    import subprocess
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ar","16000","-ac","1","-f","f32le","-"])
    return np.frombuffer(raw, dtype=np.float32)
m = WhisperModel("small", device="cpu", compute_type="int8")
for name,lang in [("en","en"),("fa","fa")]:
    audio = load(f"{name}_raw.wav")
    segs,info = m.transcribe(audio, language=lang, word_timestamps=True, vad_filter=False)
    words=[]
    for s in segs:
        for w in (s.words or []):
            words.append({"w":w.word.strip(),"start":round(float(w.start),3),"end":round(float(w.end),3)})
    json.dump(words, open(f"words_{name}.json","w"), ensure_ascii=False, indent=1)
    print(name, round(len(audio)/16000,2), len(words))
    print(" ".join(w["w"] for w in words))
    print("---")
