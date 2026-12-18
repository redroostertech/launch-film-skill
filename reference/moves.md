# Our moves

These are the moves from the App Shells film that people loved, cut straight from the final film.
They're our style. Use them in a Film, a Short or a Short with voice, but **use each move once per video**.
A move used twice stops being a moment.

Each move says what it is, why it works, and which scene in `tools/stage.html` builds it.
The App Shells scenes are drawn at 1920x1080. For a 9:16 Short, rebuild the move with the `shot`
scene (it reads the frame size) or make a new scene that uses `W` and `H`.

---

### 1. The push-in cut
![The push-in cut](../docs/moves/push-in.gif)

The camera rushes into something round in the shot (a laptop lid, a washer door, a jacket) and comes
out of the next shot still moving forward. There's never a plain cut.
**Why it works:** the video never stops moving forward, so nobody scrolls away.
**Built with:** `fight` (`whip`, `dive`), `shot` (`punch` and `out`).

### 2. Words knocked away
Seen in the same clip: "No, a dating app!" shoves the first person's words off the screen, but "app" stays
put. Three people argue over one word.
**Why it works:** the words act out the fight, so you understand it with the sound off.
**Built with:** `fight` (`typed`, `mid`).

### 3. The strange crowd
![The strange crowd](../docs/moves/sparkle-crowd.gif)

A whole street of people in the same purple suit, with an AI sparkle over every head. Everyone but her.
**Why it works:** one strange picture says the problem ("every AI app looks the same") faster than a sentence.
**Built with:** `slop`, with `heads` → `tracks.py` → `sparkle-tracks.py` placing a sparkle on every head.

### 4. The stamp
![The stamp](../docs/moves/stamp.gif)

On a quiet cream background, a small purple square hops along the line and lands where the key word belongs.
**Why it works:** after a busy scene, quiet makes the answer feel important.
**Built with:** `stamp`.

### 5. The chat box
![The chat box](../docs/moves/chat-logos.gif)

A chat box with chunky spinning 3D AI logos. The product gets dragged in and a short ask is typed.
**Why it works:** it shows where the product lives (inside your AI) without explaining it.
**Built with:** `chat`, with `art/ai3d` sprites.

### 6. A click changes it
![A click changes it](../docs/moves/click-changes-it.gif)

The film freezes, the cursor clicks a person, and their clothes switch through real options.
**Why it works:** the viewer sees the product doing something to the world.
**Built with:** `suit`.

### 7. The UI changes the scene
![The UI changes the scene](../docs/moves/ui-changes-the-scene.gif)

A search bar over the shot shows no results and she's sad. "Right here", and colour floods back while her hair changes.
**Why it works:** UI never floats around. It always does something to the person.
**Built with:** `search`.

### 8. Flying through the wall
![Flying through the wall](../docs/moves/wall-fly.gif)

The camera whips through the real app's wall of pictures, one word per stop.
**Why it works:** "endless" is shown, not said.
**Built with:** `wall`.

### 9. The panel click
![The panel click](../docs/moves/panel-click.gif)

The real side panel at a slant, and the cursor clicks the next tool's name. It says the tool's name with no title card.
**Why it works:** it teaches the real menu, so people know where to click later.
**Built with:** `panelClick` (used inside the tool scenes).

### 10. Saves become a style
![Saves become a style](../docs/moves/saves-to-style.gif)

Each kind of save becomes a full-height still-life with a serif name, then they snap into a slanted kit.
**Why it works:** the payoff is big and beautiful, never a table or a list.
**Built with:** `stash`, `apps`.

### 11. The object is the tool
![The object is the tool](../docs/moves/object-is-the-tool.gif)

The washer door becomes a record button, and the app's screens tumble inside and hang on the clothesline.
**Why it works:** the tool turns into something from that person's own world, so it sticks.
**Built with:** `wash`.

### 12. The countdown
![The countdown](../docs/moves/countdown.gif)

The line says "sixty seconds", so the salon mirror counts down from 60 and the bulbs run round like a clock.
**Why it works:** the picture acts out the words.
**Built with:** `salon`.

### 13. Gossip cards
![Gossip cards](../docs/moves/gossip-cards.gif)

Three ladies under hood dryers, and each bit of gossip pops out as a real report card.
**Why it works:** the facts come from people, not from a dashboard.
**Built with:** `salon` (`bubbles`).

### 14. The steps are the street
![The steps are the street](../docs/moves/crosswalk-steps.gif)

He sprints over a crosswalk and the stripes become the three setup steps: Copy, Paste, Allow.
**Why it works:** the setup feels fast, because it goes by at running speed.
**Built with:** `finale` (`run`).

### 15. The payoff
![The payoff](../docs/moves/payoff.gif)

The opening ask comes back, and now it works. Her kitchen bursts into flowers.
**Why it works:** the ending answers the hook with the same words.
**Built with:** `finale` (`oh`).

### 16. The crowd becomes the icon
![The crowd becomes the icon](../docs/moves/crowd-to-icon.gif)

The happy street pulls back into the app icon, then the name and slogan land.
**Why it works:** the last picture is the logo, and the logo is made of the story.
**Built with:** `finale` (`crowd`).

---

## Picking moves for a Short

A Short has room for 3 or 4 moves. Pick:

1. **One strange picture** for the problem (3, or a new one of your own).
2. **One or two moves where the UI acts on the world** (6, 7, 11, 12).
3. **One ending** (15 or 16).

A new film should add at least one move of its own. Add it here with a GIF when it's approved.
