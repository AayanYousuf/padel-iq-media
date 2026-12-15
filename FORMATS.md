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

## Top-down engine (`engine/engine2d.html`, set `"engine": "engine2d.html"` in the spec)
One continuous timeline in absolute seconds, no scenes. The court is drawn from above, x 0 to 10, y 0 (far) to 20 (near), net at y=10. Near team faces up, far team faces down.
- `players`, `ball`: same as the 3D engine (`ball` is `[t,x,y,z,arc]`, `turn` ranges flip a player's facing)
- `tags`: `[{t0,t1,text,color,w}]` pill under the logo. Colours: `good`, `bad`, `warn`, `lime`, `sky` or a hex value
- `paths`: `[{t0,t1,t2,pts,color,solid}]` a shot line drawn between t0 and t1 and faded at t2. Three points make a curve, more make a polyline
- `zones`: `[{t0,t1,pts,color,label}]`; `cones`: `[{t0,t1,from,to,spread,color}]` (spread in degrees)
- `bubbles`: `[{t0,t1,at,text,kind,w,size,dx,dy,color}]`, `at` is a player id or `[x,y]`, kind `say`, `think` or `sticker` (large centre title). Keep each under 9 words
- `pills`: `[{t0,t1,at,text,color,w}]` coloured reason labels such as `#1 ONE UP, ONE BACK`. Keep at least 1.5 m between stacked pills
- `marks`: `[{t,t1,at,kind:"check"|"cross",color}]`; `flashes`: `[t]` white flash used to hide a reset; `texts` and `end` as in the 3D engine
- Layout: nothing important below y=1560 or right of x=930. Do not stack a pill over a bubble.

## Subtitles and chips (both engines)
- `subs`: `[{t0,t1,words:[...],size,y}]` word by word subtitles, the current word is highlighted in lime. Use chunks of 2 to 4 words, default y 1290 size 64. Keep players above y 1200 on screen so the subtitles do not cover them (near team at y 15 or less).
- `chips`: `[{t0,t1,title,sub,color,y}]` a header panel under the logo (default y 425) for the score, the situation or the question.
- 3D engine only: a player with `lefty: true` holds the racket in the left hand
- 3D engine only: `mesh: [y0, y1]` draws a wire fence on both side walls between those court positions (for rules videos about the fence)
