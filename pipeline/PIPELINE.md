# How a video is made (notes for each automated run)

Read CHANNEL_GUIDELINES.md first. It overrides anything here.

1. Topic: if NEXT_TOPIC.md exists, use it (then delete it). Otherwise research and pick one not in TOPICS_DONE.md.
2. Facts: official sources first (RBI, SEBI, AMFI, Income Tax dept, PIB). Do every calculation in Python.
3. Script: Roman Hinglish captions file (one line per thought) plus a matching Devanagari voice file
   (same number of lines, English money words kept in English, numbers written as Hindi words).
   About 1,350 to 1,500 words so the voice alone runs 8:30+ with no pauses.
4. Voice: ElevenLabs, voice "Ashish" id xXkBR6e4rJbGFb4Y0JLx (owner chose it on 9 Dec 2026), model eleven_multilingual_v2, generations_count 1.
   Max 5,000 characters per call, so split into parts at a line boundary. Check credits first (account_get_usage).
   Download each part from the content url returned by creative_get_flow_run_status (curl works).
5. Timing: align.py (duration-matching DP on silencedetect segments) then build_vo.py (GAP must stay 0).
6. Visuals: the money-explainer-reels skill engine (folk2d) plus pipeline/cast.py. pipeline/story.py is the
   example from video 1: reuse the helpers, write new scenes per topic. Captions centred in the lower third.
   Make a contact sheet (sheet.py) of every scene and fix every overlap before rendering.
7. Sound: NO music. Voice untouched (no trimming, no speed change), normalised with ffmpeg loudnorm to about -14 LUFS, 48 kHz AAC 192k. At most a few very soft effects.
8. Render: render_chunks.py (resumable; about 1.5 hours for 8.5 minutes on 2 cores). Then mux with ffmpeg.
9. Thumbnail: thumb.py style, 1280x720, curiosity hook different from the title.
10. Upload: push videos/<date>-<slug>/{video.mp4,thumbnail.png,youtube_meta.json,script.txt} to this repo,
    then Metricool createScheduledPost, blogId 8617323, network youtube, type video, privacy public (owner, 8 Dec 2026: upload directly as public),
    category EDUCATION, madeForKids false, isAiGeneratedContent true,
    media https://raw.githubusercontent.com/ujjwal469/My_videos/main/videos/<folder>/video.mp4
    videoThumbnailUrl .../thumbnail.png, time 14:30 Asia/Calcutta on the upload day.
11. Add the video to TOPICS_DONE.md and push.

Characters: stickman cast (pipeline/stickman/stick.py): Rahul blue cap, Aman gold collar, Priya pink bun, Dadaji teal specs.
Every character action is keyed to the exact spoken word: ElevenLabs returns word timestamps in creative_get_flow_run_status
("words"); use them (see pipeline/stickman/tighten.py and short_story_example.py). Do NOT cut or shorten silences inside the voice (it made the words stutter in the test Short). Keep the voice exactly as generated.

Pace: the script must be calm and clear. Write short sentences with commas and full stops so the voice breathes. Target about 2.2 to 2.4 spoken words per second; if a generated part runs faster than 2.6 words per second, rewrite it with more full stops and generate again.

Faster long-video engine (from 9 Dec 2026): pipeline/long_example (eng.py props and text, story.py scenes, test.py contact sheets). About 12 minutes to render. GitHub refuses files over 100 MB, so re-encode the final mp4 at crf 24. Word timings for long voice parts: creative_transcribe_audio on the speech node (0 credits), then words_download_url.
