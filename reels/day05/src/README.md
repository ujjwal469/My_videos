Day 5 (credit card minimum due) source — based on the Day 4 pipeline, characters person2() from reels/characters/look2.py (stickman v2.1: blink added Day 5).
Needs work/ and out/, pip pycairo, Poppins font.
1. gen.json: each eleven_v3 line (speaker, content URL — expires, word times without the emotion tag). Download each to work/gNN.wav (curl + ffmpeg -ar 48000 -ac 1).
2. lines.py: lines, Roman caption chunks ("~N" = token covers N voice words), gap after each line. python3 prep.py -> work/vo.wav + work/t.json (only pure silence before/after each line shortened).
3. story.py: props (credit card, bill, laptop, notes, BYAAJ monster, KARZ pile, calendars, shield, metro interior) and one function per shot; SH = shot start times.
4. python3 sheet.py out/sheet.png -> fix overlaps -> python3 render.py (work/v.mp4).
5. python3 audio.py: SFX from sfx/ (vidIQ library; stamp + click added Day 5) on every new element -> work/mix.wav. Mux with two-pass loudnorm -15 LUFS (work/ln.txt).
6. python3 cover.py: 3 thumbnail options -> out/cover_options.png, chosen (A) -> out/thumbnail.jpg.
Lesson: eleven_v3 sometimes speaks a leading emotion tag ([curious] came out as "QUR"); keep tags to [shocked]/[excited]/[laughs]/[sad]/[warm] or none, and avoid "..." pauses when the length is tight.
