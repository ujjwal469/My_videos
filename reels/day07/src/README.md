Day 7 (instant loan app: fee pehle kati, byaaj poore ₹5,000 par) source — based on the Day 5 pipeline, characters person2() from reels/characters/look2.py (stickman v2.1).
Needs work/ and out/, pip pycairo, Poppins font.
1. gen.json: each eleven_v3 line (speaker, content URL — expires, word times without the emotion tag). Download each to work/gNN.wav (curl + ffmpeg -ar 48000 -ac 1).
2. lines.py: lines, Roman caption chunks ("~N" = token covers N voice words), gap after each line. python3 prep.py -> work/vo.wav + work/t.json (only pure silence before/after each line shortened; 0.8 s tail).
3. story.py: new props (loan app phone, ₹1,000 notes incl. dashed "ghost" note, scissors, BYAAJ METER, X mark, mobile-repair-shop background, cracked phone), DAY 7/90 corner label, "Yaad rakho" card; one function per shot; SH = shot start times.
4. python3 sheet.py out/sheet.png -> fix overlaps -> python3 render.py (work/v.mp4).
5. python3 audio.py: SFX from sfx/ on every new element -> work/mix.wav. Mux with two-pass loudnorm -15 LUFS (work/ln.txt).
6. python3 cover.py: 3 thumbnail options -> out/cover_options.png, chosen (A) -> out/thumbnail.jpg.
Lessons: Picsart transcript segments get cut off after ~300 characters — check a hidden line by cutting it out and transcribing it alone. Never pass language "ru"/other to force output; Hindi is auto-detected. "ऐप" is heard as "आप"; write "app" in English.
