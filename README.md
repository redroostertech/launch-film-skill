# launch-film

**A Claude Code and Codex skill for making product launch videos:** real-looking film shots, your real app UI acting on them, voices, music and sound.
It's the process behind the [App Shells](https://appshells.com) launch film (75 s, 16:9). Press "Watch demo" there to see the whole thing.

![The first six seconds of the App Shells launch film](docs/hook.gif)

It cost about **$22** in AI photos and clips, and took 6 days and 18 cuts.
This repo is everything we learned, written as a skill so your agent can make the next one with you, one step at a time.

## Three sizes

The skill asks which size you want first.

| | Length | Sound | Cost | Time |
|---|---|---|---|---|
| **Short** | 15–30 s | Music and sound effects | about $0–5 | about a day |
| **Short with voice** | 15–30 s | Music and 2–4 spoken lines | about $3–8 | 1–2 days |
| **Film** | 60–90 s | Voices, music and sound | about $22 | about a week |

Shorts are cut to the beat of your song (`tools/beats.py` finds it) and render in 9:16 for Reels, TikTok and Threads, or 16:9 for your site.
A Film tells the whole story, like the App Shells one.

---

## Set up

### Step 1. Pick your services and get a key from each

| Service | What it makes | Where the key is | Cost |
|---|---|---|---|
| [ElevenLabs](https://elevenlabs.io) | Voices and sound effects | Settings → API keys | A Starter plan is enough. The whole film used about 2,400 credits. |
| [fal.ai](https://fal.ai) | Video clips (Kling 4.0) | Dashboard → Keys. Add $10 to $20 of credit under Billing. | $0.235 a second, so a 4 s clip is $0.94 |
| [OpenRouter](https://openrouter.ai) | Photos (Gemini 3 Pro Image) | Settings → Keys. Set a credit limit on the key. | About $0.14 a photo |

Other choices: **Kokoro** makes voices for free on your own Mac (no acting tags), and **Runway** can make the clips instead of fal.
A Short with no voices doesn't need ElevenLabs at all. See [the provider guide](reference/providers.md).

If fal or Runway is connected to your agent as a tool, the skill uses that and you don't need its key.
Runway's connected tool and Runway's API are billed separately, so the skill never switches between them without asking.

### Step 2. Get the tools on your Mac

You need Google Chrome, Python 3.10 or newer, and these from [Homebrew](https://brew.sh):

```bash
brew install ffmpeg node python
```

### Step 3. Install the skill

```bash
git clone https://github.com/subbieworld/launch-film-skill.git ~/Developer/launch-film-skill
cd ~/Developer/launch-film-skill
npm --prefix tools install
cp -n tools/.env.example tools/.env
```

Then link it for your agent. **Claude Code:**

```bash
mkdir -p ~/.claude/skills && ln -s ~/Developer/launch-film-skill ~/.claude/skills/launch-film
```

**Codex:**

```bash
mkdir -p ~/.codex/skills && ln -s ~/Developer/launch-film-skill ~/.codex/skills/launch-film
```

### Step 4. Add your keys

Open `tools/.env` in a text editor and paste only the keys you need after the `=` signs. Never paste a key into a chat.
`.env` is in `.gitignore`, so your keys never get committed.

### Step 5. Build the free cut-out tools (once)

These cut people out of each frame so text and UI can sit behind them. They use Apple Vision on your Mac. Run this in the `tools` folder:

```bash
swiftc -O matte.swift -o matte && swiftc -O cutout.swift -o cutout && swiftc -O heads.swift -o heads
```

### Step 6. Check it

```bash
python3 tools/check_setup.py --speech elevenlabs --video fal
```

It tells you what's missing. It doesn't contact any service or spend anything.

### Step 7. Ask your agent

> Make a launch video for my app. Here's my website and a launch video I love: …

In Codex, start with `$launch-film`. The skill asks which size you want, shows you the cost before anything is paid for,
and waits for your yes at every step. The voice and clip tools only show what they'd make until you say yes.

---

## Our moves

These moves from the App Shells film are the style. [All 16, with why each one works →](reference/moves.md)

| | | |
|---|---|---|
| ![The push-in cut](docs/moves/push-in.gif) | ![The UI changes the scene](docs/moves/ui-changes-the-scene.gif) | ![The object is the tool](docs/moves/object-is-the-tool.gif) |
| The push-in cut | The UI changes the scene | The object is the tool |
| ![The countdown](docs/moves/countdown.gif) | ![The payoff](docs/moves/payoff.gif) | ![The crowd becomes the icon](docs/moves/crowd-to-icon.gif) |
| The countdown | The payoff | The crowd becomes the icon |

---

## How the Film gets made

### 1. Script first, before any pictures

Real people say the problem in their own words, then each tool answers in two or three words. The ending replays the opening, and now it works.

![Three people ask their AI for an app at the same time](docs/hook.jpg)

> "Chat... let's build an app!" / "No, a dating app!" / "No, a budget app!" *(DJ rewind)* "Why does it always look so bad?"

### 2. Voices, then music

Three characters and a narrator from ElevenLabs, acted with tags like `[excited]` and `[flat, tired]`. Then you pick the song, because it sets the pace. Every picture is timed to the finished sound.

### 3. Photos of every scene first

Each beat is planned as finished-looking frames, with the real UI already placed in them. You pick the ones you want before anything moves.

![Stills for the Dissector beat: jealous in the laundromat, the washer records, screens on the line, the map](docs/stills-first.jpg)

### 4. Photo → clip → finished shot

A photoreal still, then a 3 to 4 second Kling clip with the camera locked and lips closed (nobody ever talks on camera), then type, UI and sound on top.

![The same shot as a photo, as a clip, and finished in the film](docs/recipe.jpg)

### 5. One strange moment per beat

Hundreds of people in the same purple suit with an AI sparkle over every head. Then the answer, on a quiet cream background.

![The purple crowd, and the line that answers it](docs/crowd.jpg)

### 6. The app's real UI changes the scene

A search bar shows no results and she's sad. Then "Right here", and the wall fills while her hair turns copper. UI never just floats around.

![Search shows no results, then the wall fills and she's happy](docs/ui.jpg)

### 7. Each tool becomes a thing in that person's world

The Dissector is a washing machine that screen-records the app, with the screens hung on a clothesline. The Idea Checker is a salon mirror that counts down 60 seconds. Competitor Analysis is gossip under the hood dryers.

![The washer, the clothesline, the mirror countdown and the hood-dryer gossip](docs/tools.jpg)

### 8. The ending pays off the hook

The same three people ask again, and now it works: "...oh."

![Her kitchen bursts into flowers, he brings a bouquet, the logo](docs/ending.jpg)

### 9. Pace and ship

Every cut pushes forward into the next shot, and there's no silence. Export a 25 MB web copy and put it on your site. No video host needed.

---

## What's inside

| | |
|---|---|
| [`SKILL.md`](SKILL.md) | The process step by step: the three sizes, what to approve, the look, the costs, how to read feedback, and the checks before showing a cut |
| [`reference/short.md`](reference/short.md) | Short and Short with voice: the 8-bar plan, cutting to the beat, 9:16 |
| [`reference/moves.md`](reference/moves.md) | Our 16 moves, with a GIF of each |
| [`reference/providers.md`](reference/providers.md) | Voice and clip services: settings, billing, picking up a cut-off job |
| [`reference/app-shells-film.md`](reference/app-shells-film.md) | The App Shells film beat by beat, with what got rejected and what landed |
| [`reference/prompts.md`](reference/prompts.md) | The photo, fix-edit and clip prompt shapes that worked |
| [`reference/tools.md`](reference/tools.md) | How to run each tool |
| [`tools/`](tools) | Voices, beats, music cutting, photos, clips, page recording, cut-outs, the HTML stage, the frame-by-frame renderer (16:9 or 9:16) and the sound mix |
| [`tests/`](tests) | `python3 -m unittest discover -s tests` checks the tools without spending anything |
| [`agents/openai.yaml`](agents/openai.yaml) | Codex's name and prompt for the skill |
| [`examples/`](examples) | The approved script, the voice lines, clip prompts, a photo record and one scene file |

## What the App Shells film cost

| | How many | Cost |
|---|---|---|
| Photos (OpenRouter) | 41 | about $5.70 |
| Clips (fal.ai, Kling 4.0) | 21 | $16.21 |
| Voices and sound (ElevenLabs) | 50 takes | about 2,400 credits |
| Cut-outs, 3D, renders | | free |

Made by [Subbie World](https://github.com/subbieworld). Codex support and the voice and clip service choices are by [Michael Westbrooks](https://github.com/redroostertech). MIT license.
