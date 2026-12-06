# Lesson formats and the spec schema

Every video is a JSON spec rendered by `tools/build.py`. Study `specs/lob-depth.json` (story) and
`specs/middle-ball-quiz.json` (quiz) before writing a new one.

## The six formats (use three different ones per day)
1. **story**: tag WRONG scene (consequence, red zone, stamp) then tag RIGHT scene (fix, green zone, stamp). 3 numbered captions each.
2. **quiz**: hook, question scene with A/B labels and a 3-2-1 countdown, ANSWER scene with a check mark, caption explanation, stamp.
3. **rules**: one scene, tag RULES, three numbered captions appearing one by one over a highlighted zone and a link or label.
4. **myth**: scene one tag MYTH (cross mark on what people believe), scene two tag FACT (check mark on the truth).
5. **choice**: "A OR B?" two shots or two positions with labelled zones, answer depends on one condition (height, depth, position). State the condition.
6. **drill**: tag DRILL, numbered steps, a measured link between two players, the voice reads the instructions.

## Court coordinates
x runs 0 to 10 left to right as seen from the near end. y runs 0 (far glass) to 20 (near glass). Net at y=10.
Service lines at y=3.05 and y=16.95. z is height in metres. Near team faces the net, far team faces the camera.

## Spec fields
- `id`, `format`, `duration` (seconds, up to 20), `fps` 30, `music` (`chill`, `bright`, `driven`), `seed`, `source` (names of the sources used)
- `base`: `players` and `ball` used while no scene is active (hook, transitions)
- `texts`: absolute-time big text `{t0,t1,parts:[[text,colour],...],y,size}`
- `scenes[]`: `t0,t1`, `tag{text,color}`, `accent`, `players[]`, `ball[]`, `zones[]`, `labels[]`, `links[]`, `marks[]`, `caps[]`, `texts[]`, `stamp`. Times inside a scene are relative to `t0`.
- player: `{id,team:"near"|"far",keys:[[t,x,y],...],ring:true,skin:0-3,turn:[[t0,t1]]}` smooth movement between keys
- ball: `[t,x,y,z,arc]` linear between keys, `arc` adds a parabola of that height on the segment that starts at that key
- zone: `{t0,t1,pts:[[x,y],...],color}`; label: `{t0,t1,at:[x,y] or "playerId",dy,dz,text,color,w,h,size}`
- link: `{t0,t1,a,b,color}` arrow and metre reading between two players; mark: `{t,at,kind:"check"|"cross",color}`
- caps: up to 3 numbered lines `{i,t,parts}`; stamp: `{t,text,color,y,size}`
- `end`: `{t0,lines:[{parts,y,size}]}` closing card
- `sfx`: `[[t,"pop"|"thud"|"whoosh"|"chime"|"tick"|"ding"]]`; `voice`: `[[t,"sentence"]]` (British English, one idea per line)

## Layout rules (these keep text visible under TikTok and Instagram overlays)
- Nothing important below y=1560 or to the right of x=930 or above y=280. Caption lines at most 28 characters at the default size.
- Big centre texts between y=560 and y=1250, size at most 150. Never let two texts overlap.
- Voice lines must finish before the next line starts. Keep each under 12 words per second of gap.
- Preview with `--preview` and look at the stills before the full build.
