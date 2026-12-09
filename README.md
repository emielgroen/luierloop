# Luierloop: a baby shower arcade game for Eline & Jim

A Frogger-style game, all text in Dutch. Play as Eline or Jim, pushing the stroller across the living room past
poop diapers, the robot vacuum, the dog and the relatives (oma, opa, tante, oom). Then cross
the bath on nursing pillows, sponges and rubber ducks to put 5 babies to bed.

## Running it

1. Copy the whole `diaper-dash` folder to the party laptop (a USB stick is fine).
2. Double-click `index.html`. It opens in Chrome, Edge or Firefox. No internet or install needed.
3. Press **F** for fullscreen, pick Eline or Jim with left/right, then press **Space**.

| Key | What it does |
|---|---|
| Arrows / WASD | Move one step (left/right on the title screen picks the character) |
| Space / Enter / click | Start, continue |
| P or Esc | Pause |
| M | Sound on/off |
| F | Fullscreen |
| S (title screen) | Sprite studio (swap in your own images) |

The leaderboard (top 10, with names) is stored in the browser on that laptop, so play the whole party on one laptop.

## How it plays

- You and the stroller in front of you take up one tile together. Hitboxes are forgiving: things have to really overlap.
- **Family to the rescue.** Each game picks 3 random people from the guest list. When you die, one of them walks in,
  helps you up with a line ("BRENGT EEN STROOPWAFEL.") and you carry on from the same row, invulnerable (blinking)
  for 2 seconds. In the bath they put you on the nearest raft. When nobody's left: game over.
  Every 5000 points another guest "komt ook langs" (an extra life).
- 40 seconds per baby (the DUTJE bar). Coffee on the play mat gives +100 and +10 seconds; a pacifier in a crib +200.
- All 5 cribs full: +1000 and the next level, where everything is faster.
- Ducks that blink are about to dive under.

## Personalising

Open `index.html` in a text editor (Notepad is fine). Near the top is `CONFIG`:

```js
title:      'LUIERLOOP',
subtitle:   'EEN BABYSHOWER-GAME VOOR ELINA & JIM',
family: ['OMA', 'OPA', 'TANTE', ...],   // <- the guest list: everyone at the baby shower
helpers:    3,                          // rescuers per game
napSeconds: 40,                         // more = easier
```

## Sprites

The game has built-in 8-bit placeholder art. To swap in your own: press **S** on the title screen and drag each
image onto its card (a flat background is removed automatically), or put transparent PNGs with these names in
`assets/`: `eline`, `jim`, `diaper`, `vacuum`, `dog`, `oma`, `opa`, `tante`, `oom`, `duck`, `pillow` (3:1),
`sponge` (2:1), `crib`, `crib_full`, `coffee`, `pacifier`, `bottle`, and tiles `floor`, `rug`, `water`, `wall`, `mat`.

Eline and Jim are drawn **from behind** (they walk up the screen), each in one image together with the stroller
in front of them. Colour scheme: blue and yellow like the nursery, no pink. Eline: blond, cool street look.
Jim: slim, neat street look.

The music is an original boom-bap beat (A minor, 92 BPM) made in the browser; M turns it off.

## Backlog

- Write the Gemini (Nano Banana) prompt for a matching sprite set, then import the results.
- Put the real guest list in `CONFIG.family`.
