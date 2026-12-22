# Instagram Reels guide (@moneysimplytold)
**Mission (owner, 11 Dec 2026):** Money Simply Told is a finance page. Every video must give the viewer real knowledge they can learn from, be full of hook and curiosity, and make their interest grow second by second so they want to watch to the end. Simple words, round numbers, every concept made clear. If a video does not do this, it is not posted.
Owner's rules for the daily Reel. For Reels these win over CHANNEL_GUIDELINES.md where they differ.
Topics, education-only, no promotion and fact rules of CHANNEL_GUIDELINES.md still apply.

## Topic gate (all five must be yes, else pick another)
1. Are people living or searching this now? (web research, cite it)
2. Will the viewer learn something new?
3. Can the viewer see themselves in it?
4. Can they do something after watching?
5. Is our angle unique?
A different topic every day, checked against REELS_DONE.md. Numbers from official sources (RBI, SEBI, Income Tax, EPFO, bank pages). All sums in Python. Keep the promise made in the previous Reel's end card.

## Script (50 to 55 seconds, simple Hinglish, speak to "tum")
1. Suspense question, 0-6 s.
2. "Welcome to day N of ninety days, Money Simply Told." about 3 s.
3. Everyday example. EVERY scene ends on an open question; the real answer comes in the last 10 seconds.
4. Last line: a share task tied to the topic ("ye us dost ko bhejo jo ..."), one friend only, kind, funny, wording changes daily. On screen, small: "Follow • Day N+1: <next question>".
Write about 115 to 122 words so the natural voice is already 50-55 s. NEVER cut, speed up or trim the voice (owner: it makes words stutter).
No word that sounds like another when heard (owner heard "dil" as "bill").

## Voice
ElevenLabs voice "Ashish" xXkBR6e4rJbGFb4Y0JLx (owner chose it on 9 Dec 2026: bold, comfortable, relatable; use it for every Reel, Short and long video), eleven_multilingual_v2, generations_count 1, Devanagari with English money words in English. About 700-800 credits. Word times: creative_transcribe_audio, then words_download_url. Never retry a generation.

## Look
2D stickman, 9:16, 1080x1920. Thick ink lines with a white sticker edge, flat bold backgrounds, hero in red cap ("tum"). New creative idea, props and monsters each day: never reuse the ghosts as a template. New visual every 2-3 s (a key number may hold 3-4 s). Characters and captions act exactly on the spoken word. Captions Roman Hinglish, centred around y=1440, spoken word in yellow. Keep text out of the bottom 400 px, the top 220 px and the right 120 px. A curiosity meter or clue counter on top if it fits. Assumptions shown small on screen.

## Sound
Voice clear; effects soft and only at important moments (about 12 dB under the voice). No music. loudnorm -15 LUFS.

## Engine (reels/engine, Day 1 source)
Copy to a work folder with work/ and out/. prep.py (captions and word timing; remove its silence cutting), story.py (rig man(), ghost(), props, shots list SH), audio.py, sheet.py (contact sheet), render.py (video only, about 1 minute), then mux with ffmpeg -nostdin. cover.py makes the thumbnail. Needs pip pycairo and the Poppins font. cairo fails on scale 0, so never scale by 0.

## Recheck before posting
Contact sheet of every shot: no overlap, no cut text, spelling, sums, captions match the voice, 50-55 s, audio present, no black or frozen frames. Fix, then render.

## Thumbnail
1080x1920 jpg, everything important between y=260 and y=1660. DAY N badge, 2-3 huge words, one emotion, one shocking number. New background colour each day.

## Post
Push reels/dayNN/{video.mp4,thumbnail.jpg,caption.txt} to main, check the raw link returns 200, then Metricool createScheduledPost, blogId 8617323, network instagram, type REEL, isAiGenerated true, autoPublish true, 19:30 Asia/Calcutta, media https://raw.githubusercontent.com/ujjwal469/My_videos/main/reels/dayNN/video.mp4 and videoThumbnailUrl. Before that, getScheduledPosts: never post twice for a day.
Caption: keyword question first, short story, share line, assumptions, "Sirf jaankari ke liye, financial advice nahi.", Source line, exactly 5 hashtags.

## Analysis every 10 days (stopped 9 Dec 2026: now done every Sunday, see "Sunday report")
Reach, shares and saves per 100 views, watch time, follows by Reel. Small changes each time; big ones only if 2-3 Reels agree. Then 7 of 10 like the winners, 2 variations, 1 new. Save in reels/ANALYSIS.md.

## SEO for every Reel
Research the exact phrase people type (Hinglish, Hindi, English). Put it in the caption's first line, speak it and show it on screen early, and use it in one of the 5 hashtags.

## Weekly report (replaced: see "Sunday report" below)
Send the owner a short Hinglish report: Reels posted, best and weakest Reel and why, reach, shares, saves, followers gained, credits left, and one change for next week. Use only real Metricool numbers; if a number is missing, say so. Append it to reels/REPORT.md and push.

## If something fails
Fix and retry what costs nothing (render, push, upload). Never regenerate paid voice without the owner's OK. If the Reel cannot be ready by 7:15 PM, tell the owner plainly.

## Never repeat (owner, 8 Dec 2026)
Every topic AND every script must be unique. Before writing, read REELS_DONE.md and every reels/dayNN/script.txt. Reject the idea if the topic, the main lesson, the hook line, the story device (for example "3 monsters"), the setting or the share line has been used. Save script.txt in each day's folder. A winning topic may lead to a new question in the same category, never the same lesson again.

## Best of three
Write 3 hooks and 3 thumbnail texts, score each on curiosity, clarity in 2 seconds and honesty, and use the best. Caption: searchable first line, one emotion, one share reason. No false promise, no clickbait the video does not answer.

## Channel review (now every Sunday, not every 10 days): Claude may change direction
Compare all Reels on views, reach, engagement, shares, saves, watch time and follows, by category, hook type, story style, length and posting time. Judge a Reel only once it is 48 hours old. Claude may then change topics, hooks, style or posting time by itself, inside personal finance and the education-only rules, and tells the owner what changed and why, with the numbers. Leaving finance or changing the format of the series needs the owner's yes.
In the same review check the profile: if a better bio, name or highlight would help, write it ready to paste (Instagram's bio cannot be changed from here, so the owner pastes it).

## Same Reel on YouTube Shorts (owner, 9 Dec 2026)
From Day 2 (9 Dec 2026) every Reel is also posted to the YouTube channel Money Simply Told as a Short, the same video file.
- A separate Metricool post (createScheduledPost, blogId 8617323, network youtube), same time as the Reel (19:30 Asia/Calcutta), autoPublish true.
- youtubeData: type "short", privacy "public", category EDUCATION, madeForKids false, isAiGeneratedContent true, notifySubscribers left out.
- Title: the researched keyword first, then the hook, under 70 characters if possible, ending with #Shorts.
- Description (the post text): keyword and promise in the first line, 2-3 line summary, assumptions, "Sirf jaankari ke liye, financial advice nahi.", Source line, 3 hashtags including #MoneySimplyTold.
- Tags: 8 to 10 phrases people actually search (Hinglish, Hindi, English) plus "Money Simply Told".
- Custom thumbnail on YouTube too (owner, 9 Dec): videoThumbnailUrl = the day's thumbnail.jpg raw link. Uploads with a thumbnail can sit in "publishing" for 30+ minutes (7 Dec Short): wait, never re-post. YouTube shows a custom Shorts thumbnail only on a verified channel.
- Save youtube.txt (title, description, tags) in the day's folder. Before scheduling, check getScheduledPosts so the YouTube Short is never posted twice for a day.

## 90-day challenge (owner, 9 Dec 2026)
The challenge is 90 days: Day 1 = 2026-12-08, Day 90 = 2027-03-07. Every Reel also goes to YouTube as a Short with its own SEO title, description, tags and the thumbnail.

## Topic of the day = what people search most (owner, 9 Dec 2026)
Every day, research what Indians are searching and what is trending in money right now (news of the day, Google results and "People also ask", rising questions, seasonal events), and make the Reel on the most searched topic that is not done yet. Record the evidence in a line in REELS_DONE.md.

## Hook in the first second (owner, 9 Dec 2026)
The very first second must already be the suspense: a shocking number, a question or a surprising picture, no slow start. Then keep curiosity alive in every scene (each scene opens a new small question) until the answer near the end.

## Sunday report (owner, 9 Dec 2026) — replaces the old weekly report section
Every Sunday by 7 AM IST a separate scheduled task ("Money Simply Told Sunday report", 6:32 AM) sends the owner a Hinglish report; the daily Reel task does not send it. The report uses from real Metricool data (Instagram and YouTube), and append it to reels/REPORT.md:
1. Views, reach, likes, comments, saves, shares, followers gained, for the week and per Reel.
2. Watch time: which Reel kept people longest (average watch time and retention %), and which the least.
3. Where viewers swipe: skip rate in the first 3 seconds per Reel, and the average point where people leave (average watch time vs length); name the scene at that moment.
4. What people search: the top money questions and keywords found that week.
5. What is trending: topics rising now, and the next week's topic plan from them.
6. Credits left and one or two changes for next week.
If a number is not available from Metricool, say so; never guess it.
7. Full analysis (owner, 9 Dec 2026: replaces the 10-day analysis): reach, shares and saves per 100 views, watch time, retention, 3-second hold and follows per Reel, for Instagram and YouTube; what the winners share (topic, hook, story, length, thumbnail). Small changes each week; big ones only if 2-3 Reels agree. Save it in reels/ANALYSIS.md.
8. Changes for next week: write the next 7 topics in reels/WEEK_PLAN.md and add a dated "Changes from Sunday analysis" entry at the end of this guide (topic choice, hook, script, story, pace, visuals, thumbnail, caption/SEO). The daily Reel task must follow these from Monday.

## Self-check before every post (owner, 9 Dec 2026)
Before scheduling, watch the whole video through the contact sheet and QA strip and answer honestly: is it interesting from the first second, does every scene make me want the next one, is every number right, does every caption match the voice, does nothing overlap? If any answer is no, fix and re-render before posting.

## Owner's new rules (10 Dec 2026) — these win over anything above that differs
Owner's feedback on Day 3: the script tried to explain too many things at once and felt like advice; the voice did not sound friendly.
1. Every video is on one finance topic. Research fresh before every video (what is trending/searched today), and do proper SEO every time, separately for Instagram (caption, keyword, hashtags) and YouTube (title, description, tags).
2. ONE idea per video. Pick the single most interesting point of the topic and explain only that. No chain of rules (no "TDS + regime + late fee + ITR-U" in one Reel).
3. Explain, don't advise: show how money works through the story; no "ye karo / aaj hi check karo / file karo" lines.
4. Structure: curiosity hook in the first second -> the same intro "Welcome to day N of ninety days, Money Simply Told" -> the topic explained through an example of TWO FRIENDS talking (a real-life chat between them, a fresh situation each day) -> the answer/twist near the end -> the same closing share line with a friend.
5. Rewrite the script until it is fully unique and the best version (best of three or more drafts; reject anything that repeats a past script, hook, story or setting).
6. Voice must sound friendly and natural, like two friends chatting — not a narrator. Voice chosen by the owner after the 10 Dec samples (see Voice note in REELS_DONE.md).

## Owner confirmed (10 Dec 2026, after Day 3 remake)
- Day 3 remake (Rahul & Priya at a chai tapri) is the new baseline; Days 1-2 stay as they are (do not redo old Reels).
- Voices fixed for every Reel/Short from now on: Rahul = ElevenLabs "Shubham" (3aVSYngN97kYGwRG442x), Priya = "Sia" (ryIIztHPLYSJ74ueXxnO), model eleven_v3, one take per line, emotion tags ([curious], [excited], [laughs], [whispers]...). This replaces "Ashish" for Reels.
- Owner wants every next video BETTER than Day 3. Raise the 2D quality each day: richer scene backgrounds (props, depth, light), more expressive character acting (hands, head tilt, eyebrows, reactions while the other talks), smoother camera moves between the two friends, a fresh real-life setting every day, and a visual payoff at the twist. Check the contact sheet and fix anything that looks cluttered or overlapping.

## Topic and script come first (owner, 10 Dec 2026) — spend real effort here every day
Topic (before anything else):
1. Research today: money news of the day, Google results and "People also ask", rising searches, deadlines and seasonal events, recent Hindi/Hinglish Shorts on the subject.
2. List 3-5 candidate topics (only the 8 allowed categories), score each 1-5 on: searched now, new to the viewer, relatable, one clear surprising idea, our angle unique. Write the table and the winner's evidence in REELS_DONE.md.
3. Keep the end-card promise only if it scores well; otherwise pick the stronger topic and keep the promise for a later day.
4. Reduce the topic to ONE sentence the viewer will remember (the twist). If it needs two sentences, cut it down.
Script:
5. Write at least 3 complete drafts (different situation, hook and twist placement), each as a real chat between Rahul and Priya.
6. Score each on: hook makes you stop in 1 s, every line pushes to the next, only one idea, no advice lines, sounds like real friends, facts exact, 50-55 s (about 120-135 spoken words with eleven_v3). Rewrite the best one again before voicing.
7. Read it aloud in your head as the two friends: cut any line that sounds like a lecture or a list of rules.

## Every video unique, example through the characters, SEO + thumbnail + both platforms (owner, 10 Dec 2026)
- Every video must be unique on its own: new situation, new setting, new hook, new twist visual, new thumbnail idea. Never reuse a past story, scene layout or thumbnail layout.
- Explain through the characters' own example (Rahul and Priya's real-life situation), not by addressing the viewer as "tum" ("socho tum..." is out). The viewer learns by watching the two friends.
- Proper SEO every time, separately for Instagram (keyword in the caption's first line, 5 hashtags) and YouTube (keyword-first title under 70 characters ending #Shorts, description, 8-10 tags).
- Thumbnail: design 3 options (different words or picture), pick the best for curiosity, clarity in 2 seconds and honesty, and use it as the cover on both Instagram and YouTube.
- Then schedule the same video as an Instagram Reel and a YouTube Short at 19:30 IST.

## No next-day topic on the end card (owner, 10 Dec 2026)
Do not write "Day N+1: <topic>" (or any next-video promise) at the end of the video. The end is only the share line with a friend. Earlier "PROMISED" notes in REELS_DONE.md no longer bind the next day's topic; choose it by research.

## First 3 seconds fix (owner approved, 11 Dec 2026) — real numbers
Instagram 3-second skip rate: Day 1 28%, Day 2 37%, Day 3 54% (more than half swiped away). Average watch only 9-15 s of 52-55 s.
From Day 4:
- Frame 1 (0.0 s) already shows the most shocking point as HUGE text on screen (the number or the question), with a strong picture and movement — no slow build-up (no clock/calendar warm-up), no blank or zooming-in start.
- The very first spoken words are the surprising line itself (a question with a number/contrast), said by a character with emotion, within the first 1.5 s.
- The intro "Welcome to day N of ninety days, Money Simply Told!" moves AFTER the hook and the first story beat (around 6-9 s), said quickly in one breath, while the story visual keeps going behind it (no full-screen DAY badge / logo cards that stop the story).
- Every 2-3 s something new must answer or deepen the hook so viewers stay past 10 s.

## Owner's rules after Day 4 feedback (11 Dec 2026, afternoon) — these win over everything above that differs
Owner on the first Day 4 video: no curiosity, nothing learned, poor quality ("main khud ise nahi dekh raha, viewer kaise dekhega"). Both posts were moved to draft.
1. Length 40 to 45 seconds (not 50-55). With eleven_v3 Shubham/Sia that is about 80-90 spoken words including the intro and share line; plan for it so no line has to be dropped.
2. Hook = the first 3-4 seconds, built to force the viewer to stay: a real-life mystery the viewer cannot answer (e.g. "Maine poore saal EMI bhari... aur loan sirf ₹36,000 kam hua?"). Huge text + strong moving picture from frame 0, spoken within 1.5 s.
3. Every second must hold: curiosity and the wish to learn in every video. Each line opens a small question or answers one; nothing that is only decoration (no party/scene-setting lines with no information).
4. The video must contain an "aha" moment — the WHY behind the fact, shown visually (e.g. the EMI split into byaaj vs mool), not just a fact or a list of numbers. Max 4-5 numbers per video, each one explained on screen.
5. What makes the owner want to learn: a real-life story (Rahul & Priya feel like real friends), the "aha" moment, and a mystery/question at the start. All three in every video.
6. Sound effect on every element that appears or changes (pop, whoosh, ding, cash, stamp...), soft under the voice; still no music.
7. Captions proper: every spoken word, exact spelling, synced, readable, never covering the key visual.
8. Voice clarity: the owner heard some words not spoken clearly. After generating, transcribe every line (creative_transcribe_audio) and compare with the script; if any word is unclear or wrong, regenerate THAT line once with simpler spelling (English money words in Roman, Hindi in Devanagari, no long tags). This is the only allowed retry. Keep the voices Shubham (Rahul) and Sia (Priya).
9. Topic: fresh finance topic every day from research, proper SEO words for both platforms (as before).
10. Look: the owner will send a reference channel/video for the visual style. Until then use the stickman look (pipeline reels/day04/src, characters person2() in reels/characters/look2.py) (bigger characters with shirts and expressive faces, one idea per frame, clean backgrounds, no clutter such as info bars, toran, balloons).
11. Self-test before posting: "Would I watch this to the end, and did I learn one new thing and its why?" If not, do not schedule; tell the owner.
12. (Owner, 11 Dec 2026) The goal is to explain finance in simple, easy language, never to confuse. Every money word used in a video must be made clear on the spot in plain words (e.g. EMI = har mahine ki kist; byaaj = loan par bank ka kiraya; repo rate = jis rate par RBI banks ko paisa deta hai). If a word cannot be explained in a few words, do not use it. Explain each word so that it raises interest, not like a lecture: a funny or surprising comparison from daily life, a small reaction from the other friend, and each explanation should open the next question.
13. (Owner, 11 Dec 2026) Keep numbers normal and round so the viewer understands at once (₹45,000 / ₹5,000 / ₹2,500, "aadha"), never odd figures like ₹39,757. Choose the example's assumptions so the numbers come out round, check them in Python, and state the assumptions small on screen and in the caption.
14. (Owner, 11 Dec 2026) Every script unique AND easy to follow: in the first seconds the viewer knows who is talking, what happened and what the question is; each scene follows from the last so the viewer always knows "chal kya raha hai"; every video leaves the viewer with one piece of knowledge they did not have, shown at the end as a short on-screen line "Aaj ki seekh: ..." (an explanation, never advice). Before voicing, read the script as a first-time viewer: if any line needs outside knowledge to follow, rewrite it.
15. (Owner, 11 Dec 2026) GOAL: 1 lakh followers in the next 90 days. Content must improve a lot; every rule here must be followed every time. The owner never wants another useless video to be remade.
16. Research first, every day, before any script: news, Google results and "People also ask", rising searches, recent Hindi/Hinglish Reels and Shorts on the subject; pick a UNIQUE topic; then research the topic itself (official sources) and the SEO keywords (what exact words people type, how to pitch it).
17. Each video = a brief overview of the day's topic, explained through Rahul & Priya's real-life example. Amounts must be simple and normal so the viewer always follows what is happening.
18. Background (scene colour/setting) changes every 2-3 seconds, in bright attractive colours that pull the eye; something new appears every 2-3 s, each with its own sound effect. Nothing glitchy: no overlap, no cut text, no wrong word.
19. Voices fixed for the whole 90 days: Rahul = Shubham (3aVSYngN97kYGwRG442x), Priya = Sia (ryIIztHPLYSJ74ueXxnO), eleven_v3, friendly. Do not change them.
20. FINAL CHECK after the video is complete (write the answers in REELS_DONE.md): (a) script correct — every fact and number checked, every word explained; (b) is the video truly interesting — hook in 3-4 s, curiosity all through, an aha moment, the viewer learns one thing; (c) captions and voice match and every word is clear; (d) watch the contact sheet and QA strip for any glitch. If any answer is no, fix it before scheduling; if it cannot be fixed, do not schedule and tell the owner.
21. (Owner, 11 Dec 2026 evening) Characters stay STICKMAN (Rahul blue cap, Priya pink bow) — no AI/realistic/photo characters (the samples in reels/characters are NOT to be used). Keep improving the stickman look step by step (reels/day04/src/look.py is the base pipeline). From Day 5 use the improved characters person2() in reels/characters/look2.py (sheet: reels/characters/stickman_v2_sheet.png): Rahul navy cap, light-blue open shirt over white tee, belt, jeans, white sneakers; Priya pink kurti, ponytail with pink bow, earrings, jeans, sandals; ears, hair, nose, 8 expressions.

## Changes from Sunday analysis (13 Dec 2026) — follow from TODAY, Sunday 13 Dec (Day 6) (owner, 13 Dec 2026)
Data (full tables in reels/ANALYSIS.md): Instagram 3-s skip Day 1 28%, Day 2 37%, Day 3 54%, Day 4 51%, Day 5 37%; average watch 15.0 / 11.9 / 8.6 / 6.8 / 9.8 s. YouTube retention curves (Day 2, Day 3, 50-30-20 Shorts) all lose about half the viewers between 5 s and 12 s; after 12 s the curves are nearly flat. Saves 2 and shares 2 in 1,064 Instagram views.
1. Hook (3 Reels agree): the first spoken line must contain TWO concrete ₹ numbers in contrast about something that already happened in an everyday situation (Day 1 ₹30,000 phone -> ₹33,800; Day 5 ₹2,500 paid -> ₹500 less debt: 28-37% skip). No "could happen" or number-free hooks (Day 3 "refund atak sakta hai?", Day 4 "paise badhe phir bhi ghaate mein": 51-54% skip). Frame-0 text = the same two numbers.
2. Seconds 5-12 (big change, the main leak on 3 videos): no small talk, no setup line, no plain intro block here. Line 2 (by ~4 s) must add a new number or picture that deepens the mystery, and the first mini-reveal (one piece of the answer, e.g. "₹2,000 to byaaj kha gaya") must land before 8 s. Every line in 0-12 s carries a ₹ number or a visible change.
3. Intro: shorten to about 1.5 s — "Day N of 90, Money Simply Told!" — said quickly AFTER the first mini-reveal (around 8-10 s), over a moving story visual, never as a separate beat. (Proposal sent to the owner: move the intro to the very end. Until the owner says yes, keep this short version.)
4. Topic choice: in the topic table give "relatable" double weight. Prefer everyday money pain with a personal ₹ loss (loans, cards, salary, saving, scams, insurance claims): these won on both platforms. Rule/deadline topics (like belated ITR, weakest on both: IG 115, YT 172 views) only when the hook is a personal ₹ loss that already happened.
5. Save trigger (small): before the share line, a 2-second "Yaad rakho" card with the single number/rule from the video (e.g. "Minimum due = byaaj ka kiraya, karz nahi ghatta"), big and clean, so it is worth saving. Caption line 2: "Save kar lo, agli baar bill dekhte waqt kaam aayega" style (one line, changes daily, no advice).
6. Share line (small): name a very specific friend tied to the ₹ number in the hook (as Day 5), not a general one.
7. Script, story, pace, length: keep two friends Rahul & Priya, 40-45 s, one idea, aha visual, round numbers. Length is not the problem (Day 4-5 at 43-45 s did not hold longer); fix the first 12 s instead.
8. Visuals: from 0 to 12 s a new visual every 1.5-2 s (not 2-3 s), each tied to a number. Rest unchanged.
9. Thumbnail: show both contrast numbers from the hook (e.g. "₹5,000 MAANGE, ₹4,000 MILE?"); still 3 options, pick best. No CTR data yet, so no other change.
10. Caption/SEO: keep keyword question first line. YouTube tags: add the Hindi (Devanagari) form of the main keyword (e.g. "क्रेडिट कार्ड मिनिमम ड्यू") besides Hinglish and English.
11. Posting time: keep 19:30 IST (only Day 1 went at 17:00; one data point is not enough).
12. Topics for 14-20 Dec are in reels/WEEK_PLAN.md (research fresh each day; swap only for a bigger story, and say why).

## Owner approved (13 Dec 2026): intro moves to the END — from TODAY, Day 6 (13 Dec)
This replaces point 3 of "Changes from Sunday analysis (13 Dec 2026)" and every earlier rule that puts "Welcome to day N..." at the start or around 6-9 s.
- No spoken intro at the start. From frame 0 a small "DAY N/90" label sits in a corner (inside the safe area, never over the key visual or captions), shown only, not spoken.
- Flow: 0-4 s hook (two ₹ numbers in contrast + a new number) -> 4-8 s first mini-reveal -> story with Rahul & Priya and the aha visual -> "Aaj ki seekh" -> 2 s "Yaad rakho" card -> spoken "Money Simply Told, Day N of 90!" (about 1.5 s) -> share line with a friend.
- It is a 7-day test. Next Sunday's report must compare Days 6-13 with Days 1-5 on 3-second skip rate, average watch time and the YouTube retention curve between 5 and 12 s, and say plainly whether it helped. If it did not help, go back to the short intro after the first mini-reveal.

## Day numbering change (owner, 15 Dec 2026) — wins over the daily task's own day formula
Day 6 was missed on 13 Dec and is made late on 15 Dec (owner's order). On 15 Dec the daily task makes nothing. From 16 Dec: Day N = today's date in IST minus 2026-12-09, plus 1 (16 Dec = Day 8, 17 Dec = Day 9 ... Day 90 = 2027-03-08). Never reuse a day number already in REELS_DONE.md.

## Clarity rules (owner, 15 Dec 2026) — win over everything above that differs
Owner on Day 7 (loan app fee): "script bakwas, kuch samajh nahi aa raha kya samjha rahe ho". What went wrong: five numbers fired in one-line exchanges (₹5,000 / ₹4,000 / ₹5,500 / ₹1,000 / ₹1,500) so the viewer had to do sums; the story never set up who/what/why; the seekh ("asli keemat haath mein aaye paise se naapi jaati hai") was abstract; screens were text and bars, not the thing happening.
1. One question, one answer. The hook asks one question; later a line answers it in one plain sentence the viewer could repeat to a friend.
2. Two or three numbers at most (four only if each is on screen at once as a simple tally). No mental maths for the viewer: if a sum matters, say the result in words.
3. Tell the story in order: what happened first, then next, then the result (cause -> effect). In the first 6 s the viewer knows who, what happened and what the question is.
4. The mechanism (the WHY) is said in one simple sentence and SHOWN as the action itself (the phone screen, the button pressed, the money moving), not as a chart.
5. "Aaj ki seekh" is a concrete fact the viewer can use to recognise the situation (e.g. "paisa lene ke liye UPI PIN kabhi nahi lagta"), never an abstract slogan.
6. 15-year-old test before voicing: read every line aloud as a first-time viewer; if any line needs a pause to think, calculate or guess a word, rewrite it. Score it in the drafts table.
7. Prefer topics whose idea fits in one sentence everyone can picture (scams, bills, salary, saving, cards); skip ones that need rate maths.

## SEASON 2 — owner restarted the challenge (15 Dec 2026): 75 Reels from today, new format — WINS OVER EVERYTHING ABOVE
After the 15 Dec research (reels/research/RESEARCH_15DEC.md) the owner approved the new sample and said: "Ise ab shuru se shuru karenge… aaj se 75 reels upload karenge."
- Numbering (internal files only): Season 2 Day 1 = 15 Dec 2026 (the sample, "QR code scam"), Day N = today's IST date minus 2026-12-14 (16 Dec = Day 2 … Day 75 = 27 Feb 2027). Files in reels/season2/dayNN/. On-screen: only the "MONEY TRAP #N" series badge (owner 15 Dec: "ab koi challenge nahi" — no "Day N/75" or challenge wording anywhere).
- Format: Gullu (clay gullak mascot, narrator, voice "Krish - Natural Desi Street Vendor" wDWBkGduwZWh8SMaxiZ2) explains; Priya (flat 2D, voice Sia ryIIztHPLYSJ74ueXxnO) and other side characters act the story (fake buyer: "Kabir - Scheming and Animated" bsa5s2NZfQkB1xRlnBZA). Rahul (Shubham 3aVSYngN97kYGwRG442x) may appear in the same flat 2D style. Character poses: AI images (gpt-image-2.5-sunburst, transparent, 2:3) made with the concept sheets as references (ElevenLabs flow 4syK9Wjs8AMl7ay1WFo1: Gullu sheet node w5a5DzrHiNo7CUJSESin, Rahul/Priya sheet node 5dSrbBaumNShrYo98KxE); reuse reels/season2/day01/src/assets and add new poses only when needed (~162 credits each).
- Pipeline: reels/season2/day01/src (prep.py, lines.py, story.py with actor()/phone screens/props, sheet.py, render.py, audio.py with ducked music, cover.py). Background music allowed now: ElevenLabs Music instrumental (~450 credits), ducked under the voice; SFX on every new element.
- Script formula (research): hook = an everyday injustice with one contrast, said in 2 s; one story told in order; real-looking proof screens (SMS/UPI/app); false relief → twist; the WHY in one plain sentence; one joke/analogy; "Aaj ki seekh"; real case or official source card; share line to a specific friend; 40-45 s; max 2-3 numbers; clarity rules of 15 Dec apply.
- Topic choice: everyday money traps and scams first (relatable, shareable), checked against official sources the same day.

## Owner's standing format (15 Dec 2026, final) — wins over everything above
Owner: "Hamara channel finance ka hai jismein hum ek topic pakadte hai aur use simple language mein explain karte hai (compounding, investing, interest, loan etc.)… har ek din chhod ke 1 video, sirf aur sirf Insta… sirf explain, na koi sujhaav… 2D… ek baar jo character se video banaye, permanent wahi character, same audio, same naam… topic unique, script SEO, simple aur interesting, pehle 3-4 sec hook se bhare ho curiosity, phir ek example ke through explanation, har cheez simple aur easy to understand, proper thumbnail, caption, tags aur research. Insta mein upload hoga."
- Cadence: one Reel every alternate day (15 Dec = #1, then 17, 19, 21 Dec …), Instagram ONLY (no YouTube Shorts from now; the 15 Dec YouTube post was set to draft). The scheduled task "Money Simply Told — Instagram Reel (alternate days)" runs daily at 04:17 IST (video ready by 6 AM) and skips odd days; the Reel posts at 18:00 IST.
- No challenge wording, no "Day N/xx". No "#" / series badge at all (owner 15 Dec: "# wala hata do") — not in the video, not on the thumbnail.
- Topics: one finance concept per Reel, explained (never advised). Permanent cast and voices: Gullu (narrator, Krish wDWBkGduwZWh8SMaxiZ2), Priya (Sia ryIIztHPLYSJ74ueXxnO), Rahul (Shubham 3aVSYngN97kYGwRG442x), flat 2D + mascot look of reels/season2/day01.
- Next topics (research and verify each on the day; reorder if a topic is in the news): 1) Simple vs compound interest — "byaaj par byaaj" snowball (new angle, not Day 2's PPF age story); 2) Rule of 72 — paisa kitne saal mein double; 3) EMI ke andar kya hai — shuru mein byaaj zyada, mool kam; 4) No Cost EMI ka sach; 5) Credit score kaise banta hai (CIBIL); 6) SIP kya hai — har mahine thoda (rupee cost averaging, explained only); 7) Credit card interest-free period ka khel; 8) Emergency fund kya hota hai; 9) FD par TDS kyun kat-ta hai; 10) Sone ke gehne: making charge + 3% GST; 11) Health insurance room-rent limit (proportionate deduction); 12) Mutual fund NAV kya hai; 13) Bank ke chhupe charges (minimum balance, SMS); 14) Digital arrest scam; 15) "Galti se paise aaye" UPI call scam. Already done, do not repeat: phone EMI hidden costs, PPF ₹50/day + starting late, belated ITR/ITR-U, inflation vs savings account, credit card minimum due, loan-app processing fee, QR code scam.
- (Owner, 15 Dec 2026, 13:00) NO intro of any kind: no "Welcome", no spoken "Money Simply Told / Day N", no intro or logo card. The video ENDS with only the share line "Ye video us dost ko bhejo, jo …" (same format every time; the friend fits the topic) — nothing after it (the "MONEY SIMPLY TOLD" end card was removed from Reel #1).


## Owner's order (15 Dec 2026, 14:00) — every Reel
Owner: "Har video example ke through samjhaya jayega, background screen har 2 se 3 sec mein change hogi, har new cheez sound effect ke saath aayegi, video mein koi rush nahi hoga … script friendly, realistic, easy to understand … video subah 6 baje ready hogi aur upload shaam 6 baje hoga." Also: "# wala hata do".
- Every topic explained through ONE realistic example (Priya and/or Rahul, real-life amounts, step by step), e.g. Reel #1: same ₹1 lakh at 10% for 10 years, Rahul simple (₹2,00,000) vs Priya compound (₹2,59,374).
- New background every 2-3 s (story.py: PAL list + B(c,t,n), a new palette per shot; a long beat is split into two backgrounds).
- Every new element on screen (character, text, number, bar, coin, prop) has its own SFX event in audio.py.
- No rush: 0.35-0.5 s pause after each line, about 2.3 spoken words per second at most; if the voice is over 45 s, shorten the script, never squeeze pauses or speed up.
- Video ready by 06:00 IST, posted on Instagram at 18:00 IST (scheduled task runs 04:17 IST).
- No "#" / MONEY TRAP badge anywhere.
- Reusable assets in reels/season2/day01/src/assets: Gullu g1-g5, Priya p1-p6 (p5 cheering, p6 holding money bag), Rahul r1 (shrug with bag), r2 (shocked), r3 (holding bag), scammer s1, music.mp3.

## Changes from Sunday analysis (20 Dec 2026) — follow from Monday 21 Dec (Reel 4)
Data (full tables in reels/ANALYSIS.md, 20 Dec): Season 2 Reels 1-3 + old Day 7 on Instagram: views 116 / 110 / 197* / 143, 3-s skip 40.4% / 47.6% / 41.2%* / 53.5%, average watch 9.1 / 9.6 / 11.7* / 10.5 s of 43-45 s; 0 saves, 1 share, 0 comments, followers stuck at 2 (*Reel 3 only 13 h old). These rules sit on top of the owner's standing format (15 Dec); they change nothing in cast, voices, cadence, no-intro or education-only rules.
1. Script, seconds 4-15 (BIG change, 4 of 4 Reels agree): the average viewer leaves at the FIRST explanation/definition line, which starts at 6-11 s (Reel 1 "simple interest mila: byaaj sirf ek lakh par" at 5.8 s; Reel 2 "yaani ek number jo batata hai…" 7.9-13.6 s; Reel 3 "Board ka rate sirf sone ki keemat" 11.0 s; Day 7 "Processing fee, yaani…" 7.6 s, YouTube curve 97% -> 66% there). From now:
   - No stand-alone definition or lesson line before ~15 s. Lines 2-4 move the STORY: what happened next, a second surprise, a proof screen (bill, SMS, app), a character reacting with a question.
   - A money word is explained in at most 3-4 words inside a story line ("app ne ₹1,000 kaat liye — fees ke naam par") or on screen only; never a 5-second "yaani…" line early.
   - The full WHY comes after ~15 s, as the aha visual (unchanged).
   - Drafts table gets a new score: "0-15 s = only story, no lecture" (1-5); reject a draft below 4.
2. Topic choice (3 Reels agree): Reels where a real purchase/payment came out bigger than expected got the most reach (old Day 1 phone EMI 232, old Day 5 card minimum due 869, Reel 3 gold bill 197 in 13 h) vs pure concepts (compound 116, CIBIL 110, inflation 114, PPF 125). In the topic table give "bill shock on a real purchase/payment of this season" a bonus +3. Pure concepts (Rule of 72, NAV, SIP) only when told as a bill/payment shock ("Priya ne X diya, Rahul ne Y, kyun?").
3. Hook (small): the 13 Dec "two ₹ numbers that already happened" rule stays the default but is no longer a must (Day 7 had it and got 53.5% skip; Reel 1 without it got 40.4%). Keep the hook a contrast between two people/amounts, spoken within 2 s, at most ~12 words.
4. Frame 0 / visuals (small): frame 0 shows the money object itself big (the bill, price tag, phone screen or SMS) next to the shocked character, with the hook text; Gullu can talk over it. Rest of the visual rules unchanged (background every 2-3 s, SFX on each new element).
5. Save trigger (small; Season 2 had 0 saves): the "Aaj ki seekh" screen becomes a clean 3-line "hisaab" card (e.g. "Rate ₹1,17,000 + mazdoori ₹11,700 + GST ₹3,861 = ₹1,32,561"), held ~2 s, worth a screenshot. Caption line 2: one reason to save ("Save kar lo, agli baar bill dekhte waqt kaam aayega" style, wording changes daily, no advice).
6. Share line (unchanged): one very specific friend tied to the story (Reel 3's "dost jo shaadi ke gehne khareed raha hai" got the week's only share).
7. Pace and length (unchanged): 40-45 s, ~2 words/s, 0.35-0.5 s gaps; the leak is at 6-15 s, not at the end.
8. Thumbnail (unchanged): 3 options, pick best; no CTR data yet.
9. Caption/SEO (small): keyword question in line 1 (exact phrase from that day's research, e.g. "No cost EMI kya sach mein free hai?"); one of the 5 hashtags is the main keyword; keep "Sirf jaankari ke liye, financial advice nahi." and the Source line.
10. Posting time: keep 18:00 IST (no difference between 18:00 and 19:30 in the data).
11. Topics for 21-27 Dec are in reels/WEEK_PLAN.md (Reels on 21, 23, 25, 27 Dec; research fresh each day, swap only for a bigger story and say why).
12. Waiting for the owner (do NOT do without a yes): restarting YouTube Shorts with the same video (Day 7 got 22.4 s / 52% viewed on YouTube vs 10.5 s / 24.5% on Instagram; YouTube views fell from 3,216 to ~490 a week after Shorts stopped), and the new Instagram bio suggested in the 20 Dec report.


## Owner's order (22 Dec 2026, 22:50 IST) — ROZ REEL (wins over "alternate day" above)
Owner: "Roz reel". From 23 Dec 2026 one Reel EVERY day, Instagram only, ready by 6 AM, posts 18:00 IST. Everything else in the standing format stays the same (cast, voices, no intro, share line at the end, only explain, 40-45 s, example story, background every 2-3 s, SFX on every element). Reel number N = highest Reel number in the REELS_DONE.md Season 2 table + 1 (Reel 4 was 21 Dec; no Reel on 22 Dec; 23 Dec = Reel 5). The scheduled task is renamed "Money Simply Told — Instagram Reel (daily)". Topics for 23-27 Dec: reels/WEEK_PLAN.md (updated for daily). YouTube Shorts and the bio are still waiting for the owner's yes.
