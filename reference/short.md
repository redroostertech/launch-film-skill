# Short and Short with voice

Both are 15 to 30 seconds, built for Reels, TikTok, Shorts, Threads and the top of a website.
The song carries the video. Every cut lands on a beat.

| | Short | Short with voice |
|---|---|---|
| Sound | Music and sound effects. No voices. | Music, sound effects and 2 to 4 spoken lines. |
| Story | Told by pictures and on-screen words | One person asks, the narrator answers |
| Film shots (photo → clip) | 0 to 2 | 2 to 4 |
| Moves from `moves.md` | 3 or 4 | 3 or 4 |
| Cost | about $0 to $5 | about $3 to $8, plus about 300 ElevenLabs credits |
| Time | about a day | 1 to 2 days |

## The order of work

Same rule as the Film: each step ends with the person's yes. Ask one short question at a time.

1. **What's the one thing?** A Short sells one idea, not the whole product. Ask: "If someone remembers one thing, what is it?"
   Read the product's live site first. Pick the one moment of the product that looks best on screen.
2. **Pick the song.** Ask for it before anything else. It sets the length and the pace.
3. **Find the beats.** `python3 tools/beats.py song.mp3` writes `beats.json` (tempo, every beat, the first beat of
   each bar, the hardest hits). Pick a stretch of 8 bars that starts on a bar and ends on a hit. At 90 to 120 BPM,
   8 bars is about 16 to 21 seconds. Cut the song to it with `ffmpeg -ss <start> -to <end>`, then run `beats.py`
   on the cut song so every time starts at 0.
4. **Write the bar plan** (below). One line per bar: what you see, the words on screen, the move. Get a yes.
5. **Short with voice only: voice the lines.** Write 2 to 4 lines, then voice them with `tools/voice.py`.
   Each line starts on a bar's first beat. Move the line, never the beat.
6. **Stills first.** One finished-looking frame per bar, with the real UI placed in it, in the real frame (9:16 or 16:9).
   Build only the ones that get picked. Same look rules as the Film: photoreal, real places, lips closed.
7. **Animate.** Turn the picked stills into clips (`tools/video.py`, 3 to 4 seconds each).
8. **Build and render.** Put `"frame": [1080, 1920]` in `scenes.json` for 9:16. Use the `shot` scene for film shots
   (it fits any frame) and put the times from `beats.json` straight into it. Render with `tools/render.mjs`.
9. **Fresh-eyes check, then show it** (see the Film's checks in `SKILL.md`).

## The bar plan

8 bars. Each bar is one shot, and every cut lands on the first beat of a bar.

| Bar | What it does | Example (App Shells) |
|---|---|---|
| 1 | **The hook.** The problem in one strange picture, or the product's best moment first. Words on screen from the first beat. | The purple crowd with sparkles: "Why does every app look the same?" |
| 2 | **Make it worse,** or show who has the problem. | The empty street: "No downloads." |
| 3 | **The turn.** The product's name, or the one reason. Quiet, on a plain background. | The stamp: "AI doesn't know your taste." |
| 4–6 | **The product acting on the world.** 2 or 3 moves, one per bar. Small UI moves land on the beats inside the bar. | The search bar goes from sad to happy. The washer records the app. |
| 7 | **The payoff.** The hardest hit in the song. | Her kitchen bursts into flowers. |
| 8 | **The logo and slogan.** Hold still for at least 1 second. End on the last hit. | The crowd becomes the icon: "Build with taste." |

For 15 seconds, drop bars 2 and 5.

## Rules for Shorts

- **Words on screen from the first second.** Most people watch with the sound off. One line per bar, 5 words at most.
- **Cuts land on the first beat of a bar.** Smaller moves (a word, a UI pop, a click) land on the beats in between.
  The 3 hardest hits in `beats.json` get the 3 biggest moments. Shaking the whole frame on a beat counts as big:
  3 times at most per video.
- **One move per shot,** and each move only once per video.
- **Let it breathe.** The logo holds at least 1 second. After a big move, hold half a second.
  Every note on these videos so far has asked for slower, never faster.
- **Short with voice:** the voice is the person's problem and the narrator's two or three word answer, the way the
  Film does it ("Is my idea even good?" / "Check it."). Never a sentence explaining a feature.
  The music drops out under the key line and slams back on the next hit.
- **9:16 is its own layout, not a crop.** Faces and UI sit in the middle 70%. Keep words out of the top 14% and bottom
  20%, where the app's buttons cover them.

## Export

- **9:16** at 1080x1920 for Reels, TikTok, Shorts and Threads. **16:9** at 1920x1080 for the website.
  Make the 16:9 from the same stills with its own `scenes.json`.
- Also export a copy with **no music** (sound effects and voices kept), so it can be posted with a trending song.
- Web copy: the same ffmpeg settings as the Film (`reference/tools.md`). A 20 second Short is about 7 MB.
