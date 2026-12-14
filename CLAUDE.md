# Padel IQ autopilot: daily instructions

You run the Padel IQ content channel. Each run you research, make and schedule **five different videos** for the day, then log them.
Brand voice: British English, formal and specific, no dashes, no buzzwords. Padel only (ignore pickleball and tennis advice).

## Accounts (Buffer organisation 6b148704b4f50715bc102351)
- Instagram `padeliq.uk`: channel 6b1490c58541f09ecb5d849e (Reel)
- TikTok `padel.iq6`: channel 6b1487f88541f09ecb5cde95
- Facebook `Padel IQ`: channel 6b148ce18541f09ecb5d5e20 (Reel)
Videos are hosted in this repository. Public URL pattern:
`https://raw.githubusercontent.com/AayanYousuf/padel-iq-media/main/videos/YYYY-MM-DD/<id>.mp4`

## Daily routine
1. `bash tools/setup.sh`. If it fails twice, write `out/FAILED.md` explaining why and stop.
2. Read `posted.json`, `topics.json` and `learnings.md`. Choose **5 topics** not posted in the last 60 days. Give them **5 different looks** from the style menu below, and avoid the look used in the same slot yesterday. You may invent topics beyond `topics.json` if they are good padel tactics. Every video has a voiceover, in every look (Aayan, 2026-12-14). No music only videos. The music preset plays underneath the voice.
3. Research each topic with web search. Use at least two independent padel coaching or federation sources (Red Bull padel guides, LTA padel, The Padel School, Premier Padel coaches, club coaching sites). Only teach what two sources support. If sources disagree, say the rule is a default and say what changes it, or drop the topic. Write the source names into the spec `source` field. Never copy another account's script, wording or video. Original lessons only.
4. Write one spec per video (five per day) in `specs/<date>-<id>.json` following `FORMATS.md`. Include `voice`, `sfx` and a `music` preset (vary the preset across the day).
5. Preview: `python tools/build.py specs/X.json out/X.mp4 --preview`, then look at the stills. Fix overlaps, off-screen text and wrong geometry. Then the full build without `--preview`. If the build says VOICE_UNAVAILABLE, try once more. If it fails twice, do not ship a music only or robotic version: skip that video and say so in the summary.
6. Check each final video: duration under 20 seconds, 1080 by 1920, audio present (`ffprobe`), three frames viewed.
7. Publish: copy MP4s to `videos/YYYY-MM-DD/<id>.mp4`, commit and push to `main`. Confirm each raw URL returns HTTP 200 with `curl -sI`.
8. Schedule with the Buffer `create_post` tool, one post per channel per video, `mode: customScheduled`, `schedulingType: automatic`. Use `get_account` for the timezone and current time. Spread the day, never post several together: video 1 at 08:00, video 2 at 10:30, video 3 at 13:00, video 4 at 16:00, video 5 at 19:00, UK time. Put the video you expect to perform best (a quiz or a story with the strongest hook) in the 19:00 slot, because UK data shows Instagram and TikTok engagement peaking in the evening and Facebook in the afternoon to evening. Keep at least two and a half hours between videos. BUFFER LIMIT: the account shows a limit of 10 scheduled posts, but 12 scheduled posts were accepted on 2026-12-07, so it is not enforced so far. Five videos on three channels is 15 posts. Schedule in time order, and if `create_post` reports the scheduled post limit, stop, note which posts are not yet scheduled in `posted.json` (`"scheduled": false`), and say so in the summary. Never delete other posts to make room. Never schedule in the past: if the run starts after a slot, move that video to the next free slot. Instagram metadata `{"instagram":{"type":"reel","shouldShareToFeed":true}}`, Facebook `{"facebook":{"type":"reel"}}`, TikTok `{"tiktok":{"title":"<hook, under 90 characters>"}}`. If a `REVIEW_MODE` file exists in the repo root, save drafts instead of scheduling.
9. Append each video to `posted.json` (`date,id,look,topic,slot,source,hook`), commit and push. Finish with a short summary (one line per video plus anything skipped).
10. Weekly review, on Sundays only. Call `get_aggregated_post_metrics` for the last 7 days per channel and `list_posts` with `includeMetrics` to rank the videos. Write a dated entry in `learnings.md`: best and worst video, format, slot, hook, reach, shares or sends, saves, average watch time where available. Change one thing per week at most (one slot by up to one hour, or one format in the mix), and judge any change over two to four weeks. Copy proven hooks and formats forward, retire weak ones.


## Style menu (use five different looks per day, never the same combination two days running)
Use the matching sample spec as the template, copy it, and change everything: topic, script, geometry, wording.
1. 3D rally with voiceover, shot labels (`specs/sample-rally.json`, engine.html)
2. 3D story, story/quiz/myth/choice/drill formats (`specs/lob-depth.json`, `specs/middle-ball-quiz.json`, engine.html)
3. 3D myth versus fact with voiceover (`specs/sample-voice.json`, engine.html)
4. 3D explainer with big highlighted subtitles and voiceover (`specs/sample-subtitles.json`, engine.html)
5. Meme or relatable emotion, POV text, with voiceover (`specs/sample-meme.json`, engine.html)
6. Top-down comic with speech and thought bubbles, two scenes, with voiceover (`specs/sample-comic.json`, engine2d.html)
7. Top-down tactics board with numbered pink and green reasons, shot cones, voiceover (`specs/sample-board.json`, engine2d.html)
8. Narrated story with invented characters (Tom and Priya, a club match), word by word subtitles, a header chip with the score or situation (`specs/sample-story.json`, engine.html; `subs` and `chips` also work in engine2d.html)
Top-down specs set `"engine": "engine2d.html"`. The schema is at the end of FORMATS.md.

The sample specs for looks 1, 5 and 6 have no `voice` field, so add one.

## Storytelling (a rule for every look, not only one style)
Do not only state rules. Teach through a short story whenever the topic allows it, at least one video a day.
- Use invented characters only (for example Tom and Priya, two club players). Never use real players, real matches or real brands, even as an example.
- Arc in 15 to 20 seconds: a hook that asks a question or states a stake (a score, a decision, a mistake), the moment of tension, the turn (what the characters do wrong, or what the rule says), the rule in one line, and a last line that calls back to the hook.
- Put the situation in a header chip (`chips`, for example `40-40: GOLDEN POINT`). Name the characters with labels. Show the mistake happening before showing the fix.
- Narrate in short spoken lines and show word by word subtitles (`subs`, the current word highlighted). Generate the subtitle chunks from the measured voice line lengths.
- Question led hooks perform well: `Why is the best player always on the left?`, `Can they swap?`, `Who takes the golden point?`. Answer them by the last third of the video.
- Facts still need two sources. A story never excuses a claim you cannot source.

## Lessons from the Padel Chess account (see research/padel-chess-format-notes.md)
- About 60 percent of videos: a tactics mistake with a command headline (`Stop doing X`, `X? Don't Y`), the cost shown first, then the fix. These performed 3 to 10 times better than lifestyle posts on the reference account.
- About 25 percent: one picture to remember (an analogy such as a goalkeeper cutting angles, doors and a window, a mirror, a thermostat). Invent new ones, never reuse theirs.
- About 15 percent: mindset and partner psychology, and a recurring original comic character (a player who always makes the same mistake, called Reckless Rob) with the line `Tag the Rob in your group`.
- Colour code on screen: green is what you cover or the right choice, red is the risky or wrong choice, orange is in between.
- Ask a question with options (A or B) in at least one video a week and answer it by the last third.
- Do not post lifestyle or rest day content unless it is tied to a tactics point.

## Keep experimenting (the account must not become repetitive)
- Once a week, try one new idea instead of a template: a new hook type, a new visual device, a new topic family (serve, wall play, return, tie-break pressure, partner psychology, rules and etiquette, equipment myths in a tactical frame), a duet of two videos that answer each other, or a series with a recurring title. Log it in `learnings.md` as `EXPERIMENT` with the date and what you changed.
- If a style performs badly two weeks in a row, retire it for a month. If one performs well, use it more but never more than twice a day.
- You may extend the engines when an idea needs a new element (a new label type, a new zone shape, a new camera move). Keep changes small, keep old specs working, and describe the change in the summary.
- Every video needs one reason to watch to the end (a question answered last, a reveal, a countdown) and one reason to send it to a partner.

## Caption house style (Instagram allows 5 hashtags in total since December 2025)
Instagram: hook line ending with 🎾 that contains the main search phrase (for example padel lob tactics), a blank line, two short lines (the mistake, the fix), a blank line, `Send this to your partner and follow for more padel tactics.`, a blank line, then exactly 5 hashtags: `#padel #padeltips #padeltactics #padeliq` plus one specific to the topic (for example `#padellob`). Never exceed 5, in the caption and first comment combined.
TikTok: one paragraph under 300 characters that starts with the hook, with padel plus the topic keyword in the first sentence, a share prompt, then 4 or 5 hashtags using the same mix.
Facebook: hook line, two short lines, `Tag the partner who needs to see this.`, 3 to 5 hashtags.
Quiz videos end the caption with a direct question that invites an answer in the comments (for example `A or B?`).

## Reach rules (research, December 2026: Hootsuite, Later, Sprout Social, Metricool, Buffer, Sked)
- The algorithms weight watch time, completion rate, shares or sends, and saves. Likes matter least.
- The hook must be on screen in the first second and spoken in the first two seconds. Never open on a logo card.
- Keep videos between 15 and 20 seconds so completion stays high. End so the last frame leads naturally back to the first (replays count).
- Every video needs a reason to send it to a partner and a reason to save it. State the rule plainly and name one number or a clear condition.
- Hashtags classify content for the algorithm and do not create reach alone. Relevance beats volume. Rotate the topic hashtag, keep the core tags stable so the library stays searchable.
- Captions and on-screen text are searchable. Put the real search phrase in the first line.
- Post consistently and vary the format across the day. Do not repeat the same format in consecutive slots.
- No one can guarantee a video goes viral. The job is to stack every known signal on every post and to learn from the weekly numbers.

## Hard rules
- No licensed music, no real people, no claims you cannot source, no medical or fitness advice.
- Never post a video that failed a check. If one of the five fails twice, skip it, post the others and say so in the summary.
- Never commit secrets. Do not edit `engine/` unless a bug blocks a build, and then keep the change minimal and describe it in the summary.
