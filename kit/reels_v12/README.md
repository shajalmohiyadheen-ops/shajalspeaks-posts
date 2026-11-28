# v12 (28 Nov): COMPARE + REFER
- prep_cmp.py = prep18.py with LIM (pause cap) and BEATS (per-unit pause caps) env vars. Used LIM=0.2.
- build_ho.py: NSTEPS (cfg, default 7), STICKERS (pop-in icons/cards, 'blink' and 'card' modes), auto y under the step text.
- mix_ho.py: small pop sound per sticker.
- finish.sh reels/<k>: mix + render + assemble + voiced end card (assets/tagline_voice.wav, +14 dB, 0.2 s after body end, 0.5 s hold) + optional <k>/music.wav.
- cmp/make_audio.py: sad music under the car scene only, tape-rewind (the music reversed, 8x) at the switch back, cartoon wah-wah under Anoop's complaint. Shajal's music file and thief image are NOT in the repo (source unconfirmed).
- stickers/: Noto Color Emoji renders + REC badge. docs_src/: HTML + logos for the DM PDFs (print with headless Chrome).
- To rebuild: copy reels_v12/<k> to reels/<k>, add assets/ (bg, photo_block, footer, endcard.mov), old.wav, tag_eq.wav, then prep_cmp.py, voice_eq, finish.sh.

## Final versions (28 Nov 15:47)
- emo.py reels/<k> <first> <last> [wah_unit]: emotional track under the emotional lines only, hard stop, Shajal's rewind sound in an inserted pause, then back to normal. cmp: `emo.py reels/cmp 17 20 5`; ref: `emo.py reels/ref 15 22` then `reels/ref/extra.py` (applause at "ribbon cut", coffee pour at "Arabic coffee", like click at "Reflex ആയി അടിച്ചുപോയി"; all synthesized in sfx_extra.py).
- Needs assets/emotional_track.wav and assets/rewind.wav (Shajal's files, NOT in this repo; ask him for them).
- times_c.json here already include the inserted rewind pause.
