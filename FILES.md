# File inventory

Every file in this package, what it does, and where the working copy lives on
the production machine. Personal paths in the package scripts are generalized
to relative folders: `fonts/`, `captures/`, `output/`.

## Documents

| File | What it does | Working copy on this machine |
|---|---|---|
| README.md | Package overview and build steps | `~/workspace/animated-reel-style/README.md` |
| STYLE.md | Complete SOP: A cover making, B voice editing, C video editing, shared rules | Same text as the skill at `~/workspace/custom-skills/animated_reel_style/SKILL.md` |
| FILES.md | This inventory | `~/workspace/animated-reel-style/FILES.md` |
| .gitignore | Keeps voice recordings, renders, timings, fonts and captures out of git | `~/workspace/animated-reel-style/.gitignore` |

## Code in src/

| File | What it does | Working copy on this machine |
|---|---|---|
| src/build_covers.py | Cover variants A, B, C, Persian and English, 1080x1920, dark orange palette, grid crop safe | `~/workspace/reels-studio/work-slow/build_covers_v2.py` |
| src/edit_voice.py | Voice edit: cut long pauses and breaths only, never a word, 0.25s gaps, 1.05x, de-bass EQ, loudnorm minus 16 LUFS | `~/workspace/reels-studio/work-slow/edit_voice.py` |
| src/transcribe.py | Whisper word timestamps for caption sync and original versus edited diff | `~/workspace/reels-studio/work-slow/transcribe.py` |
| src/build_fa.py | Persian video builder, PIL frames plus ffmpeg, saved Fedra and Kalameh fonts | `~/workspace/reels-studio/work-slow/build_fa_v7.py` |
| src/build_en.py | English video builder, PIL frames plus ffmpeg, Poppins ExtraBold | `~/workspace/reels-studio/work-slow/build_en_v7.py` |
| src/build.py | Earlier combined builder, reference only | `~/workspace/reels-studio/work-slow/build.py` |

## Examples

| File | What it does | Working copy on this machine |
|---|---|---|
| examples/cover-fa-before-after.png | Approved Persian cover variant C, before and after, title «طراحی انیمیشن رایگان با گوگل» | `~/workspace/goals/instagram-growth-for-merinaaftab/files/cover-antigravity-fa-v2-c.png` |
| examples/cover-en-before-after.png | Approved English cover variant C, before and after | `~/workspace/goals/instagram-growth-for-merinaaftab/files/cover-antigravity-en-v2-c.png` |

## Not in this package, on purpose

| Item | Where it lives | Why excluded |
|---|---|---|
| Brand fonts FedraArabicDisplay-Black.ttf, Kalameh-Bold.ttf | `~/workspace/goals/instagram-growth-for-merinaaftab/files/brand/fonts/` | Commercial brand fonts, never copied to a public package without her say-so |
| Voice recordings and edited voice wav files | `~/workspace/reels-studio/work-slow/` and downloads folder | Personal recordings |
| Approved example videos reel-google-antigravity-fa-v7.mp4, reel-google-antigravity-en-v7.mp4 | `~/workspace/goals/instagram-growth-for-merinaaftab/files/` | Large renders, personal voice |
| Real site captures | `~/workspace/reels-studio/captures/` | Per-episode screenshots, refreshed each episode |
| Competitor analysis aadit-yaai-style-analysis.md | `~/workspace/reels-studio/` | Internal research notes, findings are in STYLE.md section A |
| Curiosity title skill | `~/workspace/custom-skills/curiosity_title/SKILL.md` | Separate skill, method summarized in STYLE.md section A |
| Media delivery checks skill | `~/workspace/custom-skills/media_delivery_checks/SKILL.md` | Separate skill, checks folded into STYLE.md sections B and C |
