# Animated Reel Style

Merina's animated voiceover Reel production kit: cover making, voice editing
and video editing in one system. Dark orange background, meaningful before
and after cover, big title with underlined tension word, hook clash opening,
step badges, real site captures as floating windows, clean folder cards,
word by word captions with yellow highlight, loop ending. Persian and English
versions, business AI and vibe coding topics only.

## Documents

- `STYLE.md` complete SOP in three sections: A cover making, B voice
  editing, C video editing, plus shared rules (palette, fonts, captions,
  scheduling, file naming).
- `FILES.md` inventory of every file in this package, what it does, and
  where the working copies live on the production machine.

## Code

- `src/build_covers.py` cover variants A, B, C in Persian and English,
  1080x1920. Approved default: variant C, before and after.
- `src/edit_voice.py` cuts only long pauses and breaths, never a word,
  keeps about 0.25s gaps, speed exactly 1.05x, de-bass clarity EQ,
  loudnorm I=-16 LUFS.
- `src/transcribe.py` Whisper word timings for caption sync and for the
  mandatory original versus edited voice diff.
- `src/build_fa.py` Persian video builder, PIL frames plus ffmpeg mux.
- `src/build_en.py` English video builder, PIL frames plus ffmpeg mux.
- `src/build.py` earlier combined builder, kept for reference.
- `examples/` approved cover C images, Persian and English.

## Build a new episode

1. Research inside business AI and vibe coding, Persian and English
   separately. Draft 10 titles, pick the top 3, get approval.
2. Write the English script, then Persian: before shown, better after
   shown, then how. Remind the recording tips: phone 15 cm from mouth,
   slightly angled, quiet room, door closed, near curtains or clothes,
   fan and AC off.
3. Record both voices. Run `src/edit_voice.py`, then transcribe original
   and edited voice with `src/transcribe.py` and diff word by word. Every
   spoken word must be present in the edit.
4. Screenshot the real sites and tools into `captures/`. Folders appear as
   clean labeled cards only, never real folder listings.
5. Put fonts in `fonts/`: FedraArabicDisplay-Black.ttf and Kalameh-Bold.ttf
   for Persian (brand fonts, not included in this package), Poppins
   ExtraBold for English. Never use Bahij Fedra or other lookalikes.
6. Build the video with `src/build_fa.py` and `src/build_en.py`, add
   background music clearly audible under the voice, ducked, with fades.
   Current track: "Happy Beats / Business Moves Vol. 10" by Sascha Ende,
   ende.app, CC BY 4.0, credit in the caption.
7. Build covers with `src/build_covers.py`, check the center 1080x1350
   grid crop, show variants for approval.
8. Verify: ffprobe, frames from hook, every step and ending, badge numbers
   match the spoken step, captions synced to the actual voice, no frozen
   stretch, music audible, cover inside grid crop. Approval first, then
   schedule the exact approved version.

Requirements: Python 3, Pillow, arabic-reshaper, python-bidi, ffmpeg,
faster-whisper.
