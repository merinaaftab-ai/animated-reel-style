
# Animated Reel Style: Cover, Voice, Video

Complete production SOP for Diba's animated voiceover Reels, settled 27 and 28 Dec 2026 from the @aadit.yaai reference style, her palette and fonts, and her corrections. Three main sections: A cover making, B voice editing, C video editing, plus shared rules at the end. Build every episode exactly like this, hair by hair like the reference and the approved example. Approval first: show the cover and the video, publish or schedule only the exact approved version. Fix only what she named, in only the version and language she named.

Approved example episode: Google Antigravity, hook FA «گوگل زد کلود رو ناکار کرد», EN "Google just knocked out Claude", cover variant C before and after approved 28 Dec 2026, files `cover-antigravity-fa-v2-c.png`, `cover-antigravity-en-v2-c.png`, `reel-google-antigravity-fa-v7.mp4`, `reel-google-antigravity-en-v7.mp4` in `~/workspace/goals/instagram-growth-for-merinaaftab/files/`.

Topic focus: AIs for business and vibe coding only (websites, customer dashboards, chatbots, booking, automation, business tools). Reject student, teacher, creator, job, game, entertainment and general tool-list topics before research unless the build itself is a paid business product. Research Persian and English separately, English is never a copy of Persian. Voiceover posts run every other day from 28 Dec 2026, not daily.

Script pattern: show the before, show the better after, then how («چطور فلان چیز رو از این به این درست میکنیم»). English text first, then Persian with a very strong hook. Keep "reel" singular, never "reels" in script or CTA.

## Shared canvas, palette, fonts

- Canvas 1080x1920, 30fps for video, 1080x1920 PNG for cover.
- Background: dark orange from her palette, deep burnt orange gradient and warm glow in the orange #FF7A00 family. Never plain dark, never near black. Accents yellow #FFD21F and cream #FDF6D8, text white and cream, underline in her palette, never red.
- Safe zone: titles and captions high in frame, nothing important in the bottom 320px, side margins at least 65px.
- Fonts, exact files, no substitutes:
  - Persian titles and covers ONLY her saved brand Fedra: `~/workspace/goals/instagram-growth-for-merinaaftab/files/brand/fonts/FedraArabicDisplay-Black.ttf`
  - Persian subtitle sentences, captions and folder labels ONLY her saved brand Kalameh: `~/workspace/goals/instagram-growth-for-merinaaftab/files/brand/fonts/Kalameh-Bold.ttf`
  - English titles and captions: Poppins ExtraBold.
  - NEVER download or use Bahij Fedra Arabic, Kalameh Black from GitHub, or any Fedra lookalike. They are not her fonts and she rejected them on sight (28 Dec 2026, «فونت فدرا نیست»). Fedra Display Black is heavier and wider, so auto-fit title size inside the same area with side margins, no overflow, no clipping.
- Persian fully RTL, text renders correctly, no reversed lines, no empty boxes, no ZWNJ in captions, never mix English inside a Persian sentence.
- Em dash banned completely and forever in all writing: titles, subtitles, captions, on-video text, chat replies. Use commas and colons.

## A. Cover making

The cover is a standalone poster, different from the opening frame. It must be beautiful and meaningful: the image itself tells the story of the video in one glance. Abstract floating icons with no story are rejected (28 Dec 2026, «کاورت قشنگ نیست باید با معنا باشه»).

### Competitor cover system (from the 47-post @aadit.yaai review)

- Small grey or cream teaser line on top that opens a loop: a warning, a price, a secret. It must not repeat the title. Examples FA «دیگه به ادیتور پول نده», EN "Stop paying an editor".
- Big bold title, two lines maximum, sentence case, one tension word underlined in her palette. The underlined word is the loser, the number or the impossible thing.
- One large meaningful central visual over the dark orange stage with a soft glow: a phone showing the finished result, a folder transforming into a finished reel, a crossed-out price tag, brand icons clashing over the result. The visual carries the meaning, not decoration.
- Bottom proof line with a concrete number or price in yellow: «صفر تومن، فقط ۴ قدم», "$0, only 4 steps". Specific numbers beat round claims.
- Free and open-source tool discoveries massively outperformed model news on the reference page (GitHub Tricks 4.2M views, Argus 1.2M, ROOM 327K, Google and Claude reels video 265K). Lead with the free tool and the concrete payoff, not the model announcement.

### Title and subtitle structure

- Main title says the benefit and the tool. Subtitle says the fight or the hook. Her approved example: title «طراحی انیمیشن رایگان با گوگل», subtitle «گوگل کلود رو ناکار کرد». English mirror: title "Free Animated Design with Google", subtitle "Google Just Knocked Out Claude".
- Curiosity plus a concrete noun: withhold the mechanism or the winner, never the topic. Front-load brand, number or tension in the first 3 to 5 words.
- One specific number wherever the claim allows. Brand fight when true. Free angle only when true, with the real free allowance, never invented.
- Honest promise: never write a check the content cannot cash. Title pays off in the first seconds and fully by the end. No invented prices, views or results.
- Line 2 test: write the follow-through sentence under every top title. If it cannot sustain the title, drop the title.
- Draft 10 titles across at least 5 formulas, label each with its formula, show Diba the top 3 with one-line reasoning, recommended pick first. Never change an approved title. Full method: `~/workspace/custom-skills/curiosity_title/SKILL.md`.

### Approved default layout: variant C, before and after

- Left or first side: the before, dull and plain, for example a grey folder with raw files. Arrow with the tool icon. Right or second side: the after, bright phone or window with the finished result.
- This matches her script pattern (before, better after, how) and stays readable at grid size. Variant A (folder transforming into phone, loser brand knocked aside) is the second choice when the brand fight should be louder. Variant B (phone with crossed-out editor price and zero stamp) when the money angle is the story.
- Build 3 variants when she has not chosen, all with the same approved title and subtitle, varying visual and layout only. She picks, then that variant is locked for both languages.

### Cover checks before delivery

- 1080x1920 PNG, dark orange palette, saved Fedra title and Kalameh subtitle in Persian, Poppins ExtraBold in English.
- Grid crop check: the center 1080x1350 area keeps the whole title, subtitle, visual and proof line inside the crop with side margins, sized like previous posts. A half-cut title or hook box fails delivery.
- No overflow, no clipped text, RTL correct, no empty boxes, no em dash anywhere.
- Show the cover with the video for approval. A missing cover means the package is not ready.

Cover builder: `~/workspace/reels-studio/work-slow/build_covers_v2.py` (variants A, B, C, both languages). Package copy: `src/build_covers.py` in `~/workspace/animated-reel-style/`.

## B. Voice editing

Her own voice always, both languages recorded by her. English recording first, Persian after.

### Recording tips reminder, important

Whenever Diba asks for a script or text to record, always remind her: phone 15 cm from mouth, slightly angled not straight on, quiet room with door closed, near curtains or clothes against echo, fan and AC off. Her recordings came out bassy and muffled without this.

### Cutting rules, hard

- Cut only long pauses and breaths. NEVER cut or clip a word, not even partly.
- Short pauses stay. Keep short natural gaps of about 0.25s at each cut so speech stays clear and human.
- Lesson 28 Dec 2026, never repeat: she pronounced HyperFrames correctly with a very short pause beside it, and threshold cutting deleted the whole word («اگر مکث کردم اینجا که مکث خیلی کوتاه بود کل کلمه رو حذف کردی»). Silence detection near short words is dangerous: widen keep margins around speech, merge close segments, and treat any segment shorter than a word as speech until proven otherwise.
- Start at the first word («به» or "As" in income hooks, the hook word here), no lead-in silence, no breath sound left, no word lost at sentence boundaries.

### Speed, EQ, loudness, music

- Speed exactly 1.05x. Not natural, not 1.1, not 1.5. State the speed actually applied in the delivery report.
- De-bass clarity EQ, her voice must not sound bassy, it must be smooth with clarity: high-pass 140 Hz, low shelf cut minus 10 dB at 200 Hz, mud cut minus 5 dB at 350 Hz, presence boost plus 4 dB at 4 kHz, air shelf plus 2.5 dB at 8 kHz, gentle de-esser, denoise, loudnorm I=-16 LUFS, TP=-1.5.
- Background music always, energetic instrumental under the whole video, clearly audible below the voice, sidechain ducked under speech, 0.5s fade in, 1.5s fade out. Check music at start, middle and end in both languages: audible, never above speech, never too low to hear. Current track: "Happy Beats / Business Moves Vol. 10" by Sascha Ende, ende.app, CC BY 4.0, credit line in caption: Music: Sascha Ende, ende.app (CC BY 4.0).
- Check the source for music already in it before adding a track. Never layer the same track over itself.

### Mandatory voice verification before delivery

- Transcribe the original recording word by word with timestamps, and transcribe the edited voice the same way. Diff the two transcripts line by line: every spoken word present in the edit, none clipped, in both languages separately.
- Listen to every sentence boundary the diff flags, and to the start, middle and end. A transcript match alone is not enough when a word could be half cut.
- Diff burned-in subtitles against a transcription of the actual recorded voice, not the script file. Captions follow what she actually said.
- Report built, checked and delivered as separate states, with durations of original and edited voice.

Voice editor: `~/workspace/reels-studio/work-slow/edit_voice.py`. Transcribe: `~/workspace/reels-studio/work-slow/transcribe.py` (faster-whisper, word timestamps). Package copies in `src/`.

## C. Video editing

### Reference beats, every episode

- Hook clash first 3 seconds: brand icons collide, loser knocked away with burst lines, big hook title, pain point and price or free anchor immediately, no slow intro.
- Dark orange stage throughout, one centered focal element per beat, negative space, no mascot, no clutter.
- Big title top third: light words plus key word bold white, palette underline sweeps in under the key word.
- Step badge right side: dark rounded square, white number, yellow accent line, pops in with overshoot. Badge changes exactly when the step is spoken, never the previous badge lingering into the next step, including the last step.
- Center: real site and tool pages as real screenshots in floating, slightly tilted overlapping window cards with soft shadow and traffic light dots. Screenshot or film the real page and use the capture as the animated element. Never drawn fake site UI.
- Folders are clean labeled folder cards only, cream label text, Persian labels in the Persian version. NEVER show a real folder listing, file names, file sizes or 0 KB files.
- Icons pop in with easeOutBack overshoot, stagger about 0.2s, lively and fast, never slow or lifeless.
- Word-by-word captions under the title: short chunks, bold white, current word highlighted yellow #FFD21F, synced to Whisper word timings from the edited voice. Captions high in the upper frame, never covering the hook title, never sitting under the platform like box and caption area.
- Visual change every 1.5 to 3 seconds, cuts on spoken phrases. Every step scene stays animated the whole step: waveform animating, prompt card sliding, render progress bar filling with percentage, finished result popping out. No frozen or static stretch anywhere.
- Ending loops back to the hook frame with an orange Comment pill, for example Comment "Reel". Payoff loops to the hook so replay feels continuous.

### Script and CTA

- Pattern: before shown, better after shown, then how, numbered steps spoken and shown together.
- Hook: two-brand fight or strong claim plus free or price anchor. FA example «گوگل زد کلود رو ناکار کرد», EN "Google just knocked out Claude".
- CTA: comment one keyword, she sends the exact setup. Prepared setup text for the Antigravity episode:
  سلام، این ستاپ دقیق منه:
  ۱. Google Antigravity رو بگیر: antigravity.google
  ۲. یه پوشه بساز با سه پوشه داخلش: ویدیوهای خام، رفرنس سبک، خروجی نهایی و بکشش توی Antigravity
  ۳. این رو پیست کن: Install HyperFrames, FFmpeg, Whisper and Edge TTS for me so I can make animated reels in this folder
  ۴. دو سه تا ریل وایرال بنداز توی پوشه رفرنس تا سبکت رو یاد بگیره
  ۵. ویس ضبط شده ات رو بده، رندر رو بزن، ریلت آماده میاد بیرون

### Video checks before delivery

- ffprobe the finished file: duration, streams, 1080x1920, frame rate, audio present, file size. Faststart MP4 so playback starts before full download.
- Extract and view frames: hook, every step start middle and end, ending, both languages. Check badge numbers against the spoken step, Persian RTL and folder labels, title inside safe zone, no frozen stretch by frame diffs inside scenes, no hook element reappearing mid-video, no real folder listing.
- Voice sync against the edited voice timeline, captions diffed against actual voice transcription, music audible under voice at start middle and end, speed stated as 1.05x.
- Deliver one complete checked file per language, partial renders kept apart. Show Diba before any scheduling.

Video builders: `~/workspace/reels-studio/work-slow/build_fa_v7.py` and `build_en_v7.py` (PIL frame renderer plus ffmpeg mux, captures in `~/workspace/reels-studio/captures/`). Package copies in `src/`.

### Captions and scheduling

- Caption: spoken, first person, simple and colloquial, no AI-writing signs, no bold, no decorative emoji, no em dash, links on own lines, comment code parenthesised on its own line after the opening line where a code is used, music credit line, self introduction at the end (shared rules below). Battle captions differ, see the battle skill.
- Approval first, exact approved version only. When Diba approves a voiced video, same round finalize cover and exact platform captions and schedule at the set time and destinations without waiting for another prompt, with account, duplicate, AI label, comment and readback checks. «برای امروز تنظیم کن» means schedule today for the usual time, not publish immediately.
- Times: Persian 19:00 Tehran on @merinaaftab, English 19:00 New York on @sungirlai, unless she sets another time for that episode. Voiceover posts every other day from 28 Dec 2026.
- Never mix accounts: verify the page account first, then Business Suite in a new window through that login, in Diba's own Chrome, never cloud sign-in, never enter authenticator codes. Persian only @merinaaftab, English only @sungirlai.
- AI label always on. Business Suite has no story toggle and reel label handling varies, so schedule there and remind Diba to add or check the label in the Instagram app.
- Cross-post English once to TikTok and YouTube where the series rules say so, YouTube gets a dedicated description, never the Instagram closing. Persian voiceover Instagram only unless she says otherwise.

## Shared rules

Identity: Diba is Merina, AI engineer building her business with vibe coding in public, testing business AI tools daily. Self introduction at the end of every caption:
- Persian: «من مرینام، مهندس هوش مصنوعی. هر روز هوش مصنوعی های مخصوص کسب و کار و وایب کدینگ رو تست میکنم و نشون میدم چطور باهاشون برای بیزینست سایت و داشبورد و ابزار بسازی.»
- English: "I am Merina, an AI engineer. Every day I test AIs for business and vibe coding and show you how to build websites, dashboards and tools for your business with them."

File naming and places:
- Working studio: `~/workspace/reels-studio/` with `work-slow/` scripts, `captures/` real screenshots, `aadit-yaai-style-analysis.md` competitor analysis.
- Deliverables: `~/workspace/goals/instagram-growth-for-merinaaftab/files/`, named `reel-<topic>-fa-v<N>.mp4`, `reel-<topic>-en-v<N>.mp4`, `cover-<topic>-fa-v<N>-<variant>.png`, `cover-<topic>-en-v<N>-<variant>.png`. Bump the version on every rebuild, never overwrite a version she has seen without a new version number.
- Brand fonts: `~/workspace/goals/instagram-growth-for-merinaaftab/files/brand/fonts/` (FedraArabicDisplay-Black.ttf, Kalameh-Bold.ttf). Never copy them into public packages without her say-so, they are commercial fonts.
- Skill: this file. Title method: `~/workspace/custom-skills/curiosity_title/SKILL.md`. Delivery checks: `~/workspace/custom-skills/media_delivery_checks/SKILL.md`.
- Shareable package: `~/workspace/animated-reel-style/` (README, STYLE.md, FILES.md, src scripts, example covers). Push waits until Diba creates the empty GitHub repo `animated-reel-style` on github.com/merinaaftab-ai, the connector cannot create repositories.

Pipeline order for a new episode:
1. Research topic inside business and vibe coding, Persian and English separately, real numbers and free allowances from official sources.
2. Draft 10 titles, show top 3, she picks. Write English script, then Persian, before then after then how, with recording tips reminder.
3. She records both voices. Edit voice (section B), transcribe and diff, verify every word.
4. Screenshot the real sites and tools into captures. Build video both languages (section C), frame check.
5. Build cover variants with the approved title (section A), grid crop check, she picks.
6. Show cover plus video plus exact captions. On approval, schedule same round at set times, AI label reminder, readback in Planner.
