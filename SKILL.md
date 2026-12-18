---
name: launch-film
description: How Mel makes launch videos for a product, in three sizes - a Short (15 to 30 s, music only), a Short with voice (15 to 30 s, a few lines) and a Film (60 to 90 s, the App Shells "Watch demo" film people loved, Dec 2026). Use for any launch video, demo film, product film, promo, website hero video, Reels/TikTok product video, "like the App Shells video", or a new video for Shorties, Anti Social or any app. Covers the order of work (size, reference, script, song and beats, voices, stills, clips, motion, sound, ship), what gets approved at each step, the look, our moves, the costs, the voice and video providers, and the tools in this repo. Works in Claude Code and Codex.
---

# Launch film

This is the process behind the App Shells launch film (75 s, 16:9, live on appshells.com as "Watch demo").
Mel's verdict: "Yes I love this. I don't cut it. I love it."
It took 6 days, 75 messages from Mel, 18 cuts, and about $22 of AI pictures and clips.

Mel made that film. When someone else uses this skill, "Mel" means the person you're making the video with:
their product, their words, their taste and their budget come first. The App Shells film is the worked example.

Paths like `tools/`, `reference/` and `examples/` are inside this skill's folder. Keep the video's own files
(lines, stills, clips, renders) in a folder for that video, on a roomy drive, never inside the skill.

The film works because of five choices. Keep all five in every size:

1. **Real people in real places say the customer's problem in their own words.** No feature list.
2. **Each tool becomes a thing in that person's world.** The Dissector is a washing machine that takes the app apart. The Idea Checker is a salon mirror.
3. **The real app's UI acts on the film shot.** A cursor, a search bar or a side panel click changes the scene. UI never just floats around.
4. **The camera never stops moving forward.** Every cut is a push-in, and there's no silence.
5. **Stills first, then motion.** Mel picks every frame before anything gets animated.

Read `reference/app-shells-film.md` for the whole film beat by beat, with what Mel said at each step.
Read `reference/moves.md` for our moves (with a GIF of each) before planning any shot.
Read `reference/prompts.md` before writing any picture or clip prompt.
Read `reference/tools.md` before running anything in `tools/`, and `reference/providers.md` before choosing a voice or video service.

## Step 0. Pick the size

Ask this first, before anything else. Each size is a step up in work and cost.

| Size | Length | Sound | Film shots | Cost | Time | Read |
|---|---|---|---|---|---|---|
| **Short** (easiest) | 15–30 s | Music and sound effects, no voices | 0–2 | about $0–5 | about a day | `reference/short.md` |
| **Short with voice** | 15–30 s | Music plus 2–4 spoken lines | 2–4 | about $3–8, plus about 300 voice credits | 1–2 days | `reference/short.md` |
| **Film** (hardest) | 60–90 s | Voices, music, sound | 20 or more | about $22, plus about 2,400 voice credits | about a week | this page |

- A Short sells **one idea**. A Film tells the whole story of the product.
- Shorts are for Reels, TikTok, Shorts and Threads (9:16), and the top of a website (16:9). A Film is for the website and YouTube (16:9).
- If they're not sure, suggest a Short first: it's quick, and its best shots can be reused in the Film later.

For a Short or a Short with voice, follow `reference/short.md`. For a Film, follow the order of work below.

## The order of work (Film)

Never skip ahead. Each step ends with Mel's yes. Ask her one short question at a time.

### 1. Reference: take it apart, don't copy it

- Ask which product, where the film will live (site hero, App Store, social) and the frame (16:9 for a site).
- Look at the launch films Mel sends (posts.design, refs.video, Shotbase). Pull out *how* they were made: order, pacing, how words and pictures land together, what moves.
- Write our own film. Never propose a side-by-side clone.
- Read the product's live site first: the hero line, the menu, the real tool names. Mel's first rejection was a script about one tool while the site had moved on.
- Expect more references along the way. Whenever a beat felt flat, Mel brought a new film. Study each one before answering.

### 2. Script first, before any pictures

The formula that landed on draft 6 (drafts 1 to 5 were flat feature lists and got "i hate your script"):

- **Hook, 3 voices interrupting each other**, asking their AI for an app: "Chat... let's build an app!" / "No, a dating app!" / "No, a budget app!" Then a DJ rewind scratch, then two tired lines: "Why does it always look so bad?" / "Why do I get no downloads?"
- **The turn:** the narrator names the real reason in one line ("Because AI doesn't know your taste."), then the product in one line.
- **One beat per tool, in the order of the product's real menu.** A character asks in their own words ("How did they make that app so good?"). The narrator answers in two or three words ("Dissect it."), then one line of what it does. The tool's name lands on screen.
- **The ending replays the opening ask, and now it works:** "Chat. Let's build an app." / "...oh." / "Okay. Now the dating app." / "And the budget app!"
- **Close on the name and the slogan.** "App Shells. Build with taste."
- Mel writes the hook herself and edits single lines. Take her wording exactly ("Your saves become a style guide.", not "rules").
- Leave out anything that's still "coming soon", unless Mel says otherwise.
- Fifth-grade words, short lines, no commas in on-screen text.

### 3. Voices

- Cast 3 characters plus a narrator. ElevenLabs made the App Shells voices. Local Kokoro or another speech server also works (`reference/providers.md`). Send 2 or 3 samples per part and let Mel pick (she picked by ear, and changed her mind once she'd heard them).
- Act the lines with tags: `[excited]`, `[interrupting]`, `[flat, tired]`, `[amazed, quiet]`. Plain reads got rejected. (Tags are an ElevenLabs feature. Other voices need `spoken_text` without them.)
- Run every take through speech-to-text. eleven_v4 sometimes changes words ("Chat" came out as "Chad").
- `tools/voice.py` voices `lines.json`, builds `rough.mp3` and `timing.json`. It only shows what it would make until you add `--yes`. Redo single lines with `--redo 7 --yes`.
- When a stretch of the film is silent, add a line. Mel: "there's an empty silence". Every stretch needs a voice.

### 4. Music sets the pace

- Mel picks the song ("music helps with determining the pace"). Ask for it before any pictures.
- Run `tools/beats.py` on it, so the big moments and the push-ins land on the beat.
- Cut the song to the lines with `tools/music.py`: it rewinds on the scratch, goes silent on the sad lines, and drops back in on a downbeat at the turn.
- Keep the music steady under the voices. Ducking sounded "weird" with lines this close together. Music at about -9 dB, voices at +3 dB.
- Sound effects sit under the voices. The first DJ scratch was too loud.
- Once Mel says the mix sounds good, the timing is locked. Every picture is timed to `timing.json` from then on.

### 5. The look: real film, made from stills

What got rejected, in order: black-and-white photos, posed people talking at the camera, cartoon or painted people ("too cartoony... i prefer like realism but good realism"), and a person standing in a street saying a line they'd say at home.

What works:

- **Photoreal 35 mm film.** Warm, dim, golden, grainy. Real skin with pores. Messy, lived-in places where nothing matches (different cars, different shops, clutter).
- **Each person sits where they'd really say the line:** a kitchen at night with a laptop, a laundromat on a phone, a salon chair.
- **Nobody ever talks on camera.** Lips stay closed. The voices come only from the soundtrack. "ai gets the lip syncing bad".
- **Recurring characters.** The grandma in the laundromat comes back in the salon and becomes Pearl, the teacher. A good still that didn't fit gets used later ("i dont wanna waste that one").
- **One surreal moment per beat:** a street full of people in the same purple suit with an AI sparkle over every head; a kitchen that bursts into flowers.

The recipe for every shot:
**still (gemini-3-pro-image, $0.14) → a fix edit if needed → Mel's OK → Kling 4.0 image-to-video, 3 or 4 s, locked camera, lips closed ($0.70 to $0.94) → cut people out with `matte` so type and UI can sit behind them.**
Never let text-to-video invent the world.

### 6. Stills of every beat before animating

Mel: "i wish you had sent me stills of each scene first so we could plan."

- For each beat, send finished-looking 1920x1080 frames with the real UI placed in them, often 2 to 5 frames per beat ("7a", "7b", "7c"), plus one line on what moves.
- Offer options when you're unsure. Build only the frames she picks.
- Then animate the whole beat and send the cut.

### 7. Motion and type

- **Type:** one calm line, about 68 px on a 1080p frame, medium weight, word by word, no commas. Never chat bubbles, boxes or giant words ("why are you type animations so bad... we are going for premium").
- **Transitions come from the scene.** Push into the laptop lid, the washer door or her cream jacket, and come out of the next shot still rushing forward. Mel: "the speed between scenes could be increase with like a push in animation", then "omg the speed is perfect now". Match that pace from then on.
- **UI acts on the shot:** a search bar shows 0 results and she's sad, then "Right here" and the wall fills while her hair changes colour. A click on a purple suit cycles three outfits. The real side panel slides in at the same slant as the cards, and the cursor clicks the tool's tab.
- **The picture acts out the words.** The line says "sixty seconds", so the mirror counts 00:00:60 down to zero.
- **Show every kind of input the tool takes** (photos, links, screenshots, videos). Check the product's code for what's really supported.
- **Payoffs are big.** A table with connecting lines was "not exciting enough". The style guide became full-height colour still-lifes instead.
- **Each move once.** `reference/moves.md` lists ours. Add at least one new move of your own per video.
- 3D where it helps: chunky spinning AI logo tiles in a chat box.

### 8. Sound design

- Lay real sound under every shot: the kitchen hum, laundry machines, salon foils, crowd footsteps that swell, whips and thuds on the push-ins.
- Kling adds its own music to clips. Drop the clip's sound.
- Build the mix from layers placed in seconds (`tools/mix.py` is the final one). Mix in batches of 60, because one huge ffmpeg mix hangs or cuts off the end.

### 9. Ship

- Mel wanted the whole film, not a short cut.
- Web copy: H.264 high profile, CRF 24, maxrate 3M, +faststart, AAC 128k. That made 25 MB for 75 s. Add a poster frame from 0.05 s and `preload="none"`. No video host is needed.
- On the App Shells site, pushing to main deploys, so push only on Mel's own yes.

## Voice and video services

Pick these once per video and write them down. `reference/providers.md` has the settings.

- **Voices:** ElevenLabs (made the App Shells film), local Kokoro (free, runs on your Mac, no acting tags), or any OpenAI-compatible speech server.
- **Clips:** fal.ai (Kling 4.0 made the App Shells film) or Runway. If the service is connected to your agent as a tool, use the tool. Otherwise the scripts need an API key in `tools/.env`.
- **Runway's connected tool and Runway's API are billed separately.** Never switch from one to the other without asking.
- `python3 tools/check_setup.py --speech elevenlabs --video fal` checks what's missing without spending anything.
- `voice.py` and `video.py` only show what they'd make and what it costs. They spend money only with `--yes`.
- If a clip's wait gets cut off, run `video.py` again with `--resume`. It picks up the same job instead of paying again.
  If the job's ID was never saved, check the service's dashboard before trying again.

## Money

State the cost before every paid step, and give a running total ("you've used about $5.68 on the hook"). Make photos one at a time. Stop after two misses on the same shot and ask.
Installing this skill is never a yes to spend. A yes covers only the step and the amount you quoted.

| Step | Service | Cost |
|---|---|---|
| Photo or photo edit | OpenRouter, gemini-3-pro-image | about $0.14 each |
| Clip | fal.ai, Kling 4.0 at 1080p | $0.235 a second (3 s $0.70, 4 s $0.94) |
| Clip | Runway gen4_turbo / gen4.5 | check Runway's current price |
| Voices and sound effects | ElevenLabs | credits (about 2,400 for the whole film) |
| Voices | local Kokoro | free |
| Beats, 3D, sparkles, cut-outs, recordings, renders | on the Mac | free |

The App Shells film: 41 photos ($5.70), 21 clips ($16.21; 4 of them from a rejected first look), about 2,400 ElevenLabs credits.
Higgsfield was ruled out as too expensive for this.

## How Mel gives notes, and what to do

- "wtf", "lame", "whack": the idea is wrong, not the polish. Go back to stills with a new idea, and look at her reference again.
- "meh... can still be improved": keep the idea and make it bigger or more complete.
- "omg", "in love", "next!!!": lock it. Never touch an approved beat unless she asks.
- "Yes, animate them" or "Yes, make it": spend only what you quoted.
- She sends a screenshot with a note: fix that exact frame.

## Before showing any cut

1. **Watch it yourself** at full speed with sound. Check every line against the on-screen words with speech-to-text.
2. **Then a fresh-eyes check.** Start a new helper agent that hasn't seen the work. Give it the cut, a sheet of one frame per second
   (`ffmpeg -i cut.mp4 -vf "fps=1,scale=240:-1,tile=8x10" sheet.jpg`), the approved script or bar plan, and this list.
   Ask it to report every problem with the second it happens at. The maker always misses things in their own work. Fix what it finds,
   and only then send the cut.

The list:

- No dead air (Film). Cuts on the bar, and words on screen from the first second (Shorts).
- Nobody's lips move. No other brands' logos up close (clean them out with an edit). No private rows from the app (Admin, account, Experiments).
- Numbers on screen are true or deliberately round (the wall had 715 picks, so the screen says "Endless", not "12k").
- Text never touches the frame's edges. In 9:16, nothing important in the top 14% or bottom 20%.
- Each move is used once. The logo holds still for at least a second.
- The frame size, length, and sound are right (`ffprobe cut.mp4`).
