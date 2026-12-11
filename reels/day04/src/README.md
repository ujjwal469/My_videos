Day 4 FINAL (mehengai vs savings) source — the new "premium stickman" pipeline; start here for Day 5+.
Needs work/ and out/, pip pycairo, Poppins font.
1. gen.json: each eleven_v3 line (speaker, content URL — expires, word times without the emotion tag). Download each to work/gNN.wav (curl + ffmpeg -ar 48000 -ac 1).
2. lines.py: which lines, Roman caption chunks ("~N" = token covers N voice words), gap after each line. python3 prep.py -> work/vo.wav + work/t.json.
3. look.py: characters person(...,"R"/"P") with shirts, expressive faces (smile, talk, explain, joy, laugh, shock, worry, think, smug), text/pill/glow helpers.
4. story.py: props (passbook, bank, gift, cart, items, price tag, coins, seesaw) and one function per shot; SH = shot start times from chunk starts T(k). New bright background every shot.
5. python3 sheet.py out/sheet.png (contact sheet: start, middle, end of every shot) -> fix overlaps -> python3 render.py (work/v.mp4).
6. python3 audio.py: real SFX from sfx/ (vidIQ sound-effect library) on every new element, ~12 dB under voice -> work/mix.wav. Mux with loudnorm -15 LUFS.
7. python3 cover.py: 3 thumbnail options -> out/cover_options.png, chosen -> out/thumbnail.jpg.
Clarity check: upload work/vo.wav (Picsart upload command) and run picsart_media_transcribe; every word must be heard as written.
