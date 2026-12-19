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
| Controller | D-pad or left stick to move, Cross/B or Circle/A to start, Options/+ to pause, Share/Create/- to pause and press again to go back to the start menu |
| P or Esc | Pause (then Q: back to the start menu) |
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
- Coffee on the play mat gives +100; a pacifier in a crib +200.
- Optional nap timer (off by default): set `napTimer: true` and each baby wakes up after 40 seconds (the DUTJE bar);
  coffee then also gives +10 seconds.
- All 5 cribs full: +1000 and the next level, where everything is faster.
- Ducks that blink are about to dive under.

## 2 players: the race

Two boards side by side on one keyboard: the left player uses **WASD**, the right player the **arrows**.
After a 3-2-1 countdown both race to put 5 babies to bed; whoever does it first wins. Both boards share the
same traffic (same relatives, bakfietsen and ducks at the same moment), so it's fair.

- Each player has 3 rescuers (bottles in the bottom bar). Fall, and a guest helps you up in about 1.5 seconds,
  on the same row, like in solo mode.
- Out of rescuers? You stand still for **10 seconds** (a countdown shows on your board), then you go back to the
  doormat with 3 new rescuers. Your babies stay in bed.
- Coffee on the safe middle row gives you an extra rescuer in a race (up to 5), since points don't count there.
- The penalty is real waiting time, nothing is added to the clock: whoever gets all 5 babies in bed first, wins.
- With the nap timer switched on, a baby waking up counts as a fall.
- The results screen shows the winning time, the other player's result, falls and how many times each player had to sit out.
  The title screen lists the 5 fastest races.

## Controllers

PS4, PS5 (DualSense) and Switch Pro controllers work over Bluetooth, no install needed. Use **Chrome** (Safari also
works; Firefox on a Mac is unreliable).

1. Pair them in macOS: System Settings > Bluetooth. PS4/PS5: hold **Share + PS** until the light flashes.
   Switch Pro: hold the small **sync** button on top.
2. Open the game. The browser only sees a controller after you press a button on it.
3. Solo: any controller plays. Race: on the title screen, switch to 2 players, then press a button on each
   controller. The first one takes the left side, the second the right. The label under each player shows which
   controller is theirs (`WASD / PS4`). The keyboard keeps working too, so you can mix a controller and a keyboard.

Controllers rumble when you fall (PS4/PS5 in Chrome). If a controller disconnects mid-race, the game pauses.
To free a controller's side on the title screen, press Share/Create/- on it; the next controller that presses a
button takes that side.

## Personalising

Open `index.html` in a text editor (Notepad is fine). Near the top is `CONFIG`:

```js
title:      'LUIERLOOP',
subtitle:   'EEN BABYSHOWER-GAME VOOR ELINA & JIM',
family: ['OMA', 'OPA', 'TANTE', ...],   // <- the guest list: everyone at the baby shower
men: ['Emiel', 'Erik', ...],             // <- men arrive as grandpa/uncle, everyone else as grandma/aunt
helpers:    3,                          // rescuers per game
napTimer:   false,                      // true = babies wake up if you take too long
napSeconds: 40,                         // more = easier (only with napTimer on)
raceHelpers: 3,                         // race: rescuers before you get a penalty
racePenalty: 10,                        // race: seconds you stand still when your rescuers run out
raceMaxHelpers: 5,                      // race: most rescuers you can save up with coffee
raceRescueSpeed: 2,                     // race: how much faster a rescue is than in solo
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

The current set in `assets/` was made with Gemini (Nano Banana). Tiles are one repeat of the pattern; the water
tile spans 2x2 cells so its waves stay visible.

Prompts for generating a matching sprite set with Gemini (Nano Banana) are in `SPRITE-PROMPTS.md`.

## Backlog


