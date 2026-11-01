# Puck the Duck

![Puck the Duck](images/banner.png)

Welcome to the show! Roll the die to pick your lane, then drop Puck, a rubber duck, down a tall game-show board
and watch him bounce for prizes: pop bumpers, triangles, paddle wheels, J ramps that launch him into the air,
tunnels, point lanes, chutes, drop targets, candy and a sliding X2 ring, all the way down to the prize slots.
Will he land on the 25K jackpot, or a 0? Good luck!

By **jaychugstein** · MIT License · Made for the **Arduboy FX and FX-C** (it uses the FX flash chip).
I made it with hopes of one day seeing it enjoyed on the **POOM** too.

**Play it in your browser:** https://jaychugstein.github.io/Puck-The-Duck/ (works on phones too)

![](images/screenshot1.png) ![](images/screenshot2.png)
![](images/screenshot3.png) ![](images/screenshot4.png)
![](images/screenshot5.png) ![](images/screenshot6.png)
![](images/screenshot7.png) ![](images/screenshot8.png)
![](images/screenshot9.png)

## Controls

A and B do exactly the same thing everywhere, so it doesn't matter how your device maps them.

| Button | What it does |
|---|---|
| A or B | Start · next screen · show the whole speech bubble / turn the page |
| Up / Down | Sound on or off (sound screen) |
| A or B | Roll the die, then press again to stop it: that's your lane (1-6) |
| Right (or A / B) | Play again (score screen) |
| Left | Back to the title (score screen) |

Once Puck drops, it's all gravity and luck: sit back and watch him bounce.

## Scoring

- **Prize slots:** 1K · 2K · 8K · 0 · **25K** · 0 · 8K · 2K · 1K
- **Pop bumpers** +50 · **paddle wheels** +50 · **triangles** +15 · **slingshots** +75 · **pegs** +10
- **J ramps** launch him for a **RAMP JUMP** +150 (once each per drop)
- **Point lanes and chutes:** 50 to 500 for falling through
- **Candy** +100 each: a different scatter every drop
- **Drop targets:** knock down all three in a bank for +1000 and **X2**
- **The X2 ring** slides back and forth: go through it to double the slot prize
- **The golden peg** (a different one every drop): +1000
- Land without touching the walls: +1000
- Every drop is different. Your best score is saved.

## Install

Load `release/PuckTheDuck.arduboy` with any FX-aware uploader or cart builder (for example the Arduboy Cart
Builder, the Arduboy Web Flasher or the Arduboy-Python-Utilities). Or use the separate files:
`release/PuckTheDuck.hex`, `release/PuckTheDuck-fxdata.bin` (the FX data) and `release/PuckTheDuck-fxsave.bin`
(the game's own 4K save block, where the best score is kept, so it never touches other games' saves).

The game is built with `ARDUBOY_NO_USB` to save space, like most cart games: to upload something else afterwards,
press reset when the uploader asks.

## Building from source

The sketch is in `PuckTheDuck/` and needs the **Arduboy2**, **ArduboyFX** and **ArduboyTones** libraries.

* **Arduino IDE:** open `PuckTheDuck/PuckTheDuck.ino`, pick an Arduboy FX board, compile, then upload
  `PuckTheDuck/fxdata/fxdata.bin` as the FX development data (it holds the data and the save block together).
* **Command line:** `./build.sh` (set the library paths at the top) → `build/PuckTheDuck.hex`.

All the art and the board layout come from Python scripts in `art/` (needs numpy and Pillow; the logo uses the
Noto Sans CJK Black font):

```
cd art
python3 puck.py       # Puck himself, facing you, in 3 poses (waving, wing out, blinking)
python3 duck.py       # the little rubber duck that bounces down the board -> PuckTheDuck/duck.h
python3 board.py      # lays out the board, keeping a puck-wide gap around every obstacle -> PuckTheDuck/board.h
python3 duckart.py    # the title screen, the sound screen's words and the 3D die
python3 fxpack.py     # writes PuckTheDuck/fxdata/ and PuckTheDuck/fxdata.h
python3 check.py 9    # optional: lists any obstacles closer together than the puck can pass
```

`art/font.h` is the Arduboy2 5x7 font (it's stored on the FX chip in the game).

## Browser version

`docs/` is a small web page that runs the real game files in the
[Ardens](https://github.com/tiberiusbrown/Ardens) emulator (MIT, by Peter Brown). It's served by GitHub
Pages from the `docs` folder.

## License

MIT — see [LICENSE](LICENSE). Uses the Arduboy2 (BSD 3-Clause), ArduboyFX (CC0) and ArduboyTones
(BSD 3-Clause) libraries.
