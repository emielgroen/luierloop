# Luierloop: a baby shower arcade game for Eline & Jim

A Frogger-style game, all text in Dutch. Play as Eline or Jim, pushing the stroller across the living room past
poop diapers, the robot vacuum, the bakfiets and the relatives (oma, opa, tante, oom). Then cross
the bath on nursing pillows, sponges and rubber ducks to put 5 babies to bed.

## Running it

1. Copy the whole `diaper-dash` folder to the party laptop (a USB stick is fine).
2. Double-click `index.html`. It opens in Chrome, Edge or Firefox. No internet or install needed.
3. Press **F** for fullscreen. Up/down (or **1**/**2**) picks 1 player or 2 players (race),
   left/right picks Eline or Jim (in the race: who plays on which side), then press **Space**.

| Key | What it does |
|---|---|
| Arrows / WASD | Move one step. In the race the left player uses WASD, the right player the arrows |
| Up/down or 1/2 (title screen) | 1 player or 2 players (race) |
| Space / Enter / click | Start, continue |
| P or Esc | Pause |
| M | Sound on/off |
| F | Fullscreen |
| S (title screen) | Sprite studio (swap in your own images) |

The leaderboard (top 10, with names) and the fastest races are stored in the browser on that laptop, so play the whole party on one laptop.

## How it plays

- You and the stroller in front of you take up one tile together. Hitboxes are forgiving: things have to really overlap.
- **Family to the rescue.** Each game picks 3 random people from the guest list. When you die, one of them walks in,
  helps you up with a line ("BRENGT EEN STROOPWAFEL.") and you carry on from the same row, invulnerable (blinking)
  for 2 seconds. In the bath they put you on the nearest raft. When nobody's left: game over.
  Every 5000 points another guest "komt ook langs" (an extra life).
- 40 seconds per baby (the DUTJE bar). Coffee on the play mat gives +100 and +10 seconds; a pacifier in a crib +200.
- All 5 cribs full: +1000 and the next level, where everything is faster.
- Ducks that blink are about to dive under.

## 2 players: the race

Two boards side by side on one keyboard: the left player uses **WASD**, the right player the **arrows**.
After a 3-2-1 countdown both race to put 5 babies to bed; whoever does it first wins. Both boards share the
same traffic (same relatives, bakfietsen and ducks at the same moment), so it's fair.

- Rescuers are unlimited in the race, but falling costs time: a guest helps you up (2.4 seconds) and you start
  again on the doormat, like Frogger. Your babies stay in bed.
- The nap timer still counts: if it runs out, the baby wakes up and you go back to the start.
- The results screen shows the winning time, how many babies the other had, and how often each fell.
  The title screen lists the 5 fastest races.

## Personalising

Open `index.html` in a text editor (Notepad is fine). Near the top is `CONFIG`:

```js
title:      'LUIERLOOP',
subtitle:   'EEN BABYSHOWER-GAME VOOR ELINA & JIM',
family: ['OMA', 'OPA', 'TANTE', ...],   // <- the guest list: everyone at the baby shower
helpers:    3,                          // rescuers per game
napSeconds: 40,                         // more = easier
raceBackToStart: true,                  // race: back to the doormat after falling (false = stay on your row)
raceDeathSeconds: 2.4,                  // race: how long a fall costs
```

## Sprites

The game has built-in 8-bit placeholder art. To swap in your own: press **S** on the title screen and drag each
image onto its card (a flat background is removed automatically), or put transparent PNGs with these names in
`assets/`: `eline`, `jim`, `diaper`, `vacuum`, `bakfiets` (2:1), `oma`, `opa`, `tante`, `oom`, `duck`, `pillow` (3:1),
`sponge` (2:1), `crib`, `crib_full`, `coffee`, `pacifier`, `bottle`, and tiles `floor`, `rug`, `water`, `wall`, `mat`.

Eline and Jim are drawn **from behind** (they walk up the screen), each in one image together with the stroller
in front of them. Colour scheme: blue and yellow like the nursery, no pink. Eline: blond, cool street look.
Jim: slim, neat street look.

The music is an original boom-bap beat (A minor, 92 BPM) made in the browser; M turns it off.

## Backlog

- Write the Gemini (Nano Banana) prompt for a matching sprite set, then import the results.

