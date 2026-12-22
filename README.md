# Puck the Duck

![Puck the Duck](images/banner.png)

Welcome to the show! Roll the die to pick your lane, then drop Puck, a rubber duck, down a tall game-show board
and watch him bounce for prizes: pop bumpers, wall bumps, triangles, paddle wheels, sliding bars, spring pads that fire him
back up the board, tunnels, point lanes, chutes, drop targets and candy, all the way down to the prize slots.
Will he land on the 25K jackpot, or a 0? Good luck!

By **Jay Chugstein** (jaychugstein) · MIT License · Made for the **Arduboy FX and FX-C** (it uses the FX flash chip).

## Get it

- **In your browser:** [play it now](https://jaychugstein.github.io/Puck-The-Duck/) (works on phones too)
- **On your Arduboy, the easy way:** [open this page and click once](https://jaychugstein.github.io/Arduboy-Collection/). It puts all 15 of my games on an FX or FX-C, this one included, and replaces what's on there now
- **Just this game, on an Arduboy FX-C** (USB-C socket): [download PuckTheDuck-FX-C.arduboy](https://github.com/jaychugstein/Puck-The-Duck/raw/main/release/PuckTheDuck-FX-C.arduboy)
- **Just this game, on an Arduboy FX** (micro USB socket): get PuckTheDuck.arduboy from [Releases](https://github.com/jaychugstein/Puck-The-Duck/releases/latest)
- To put a download on, open the [Arduboy Web Flasher](https://bateske.github.io/ArduboyWebFlasher/) in Chrome or Edge and pick the file
- **On your POOM:** [install it from this page](https://jaychugstein.github.io/POOM-Apps/#arduboy)
- **All 15 of my games together:** [The Jay Chugstein Collection](https://github.com/jaychugstein/Arduboy-Collection)

![](images/screenshot1.png) ![](images/screenshot2.png)
![](images/screenshot3.png) ![](images/screenshot4.png)
![](images/screenshot5.png) ![](images/screenshot6.png)
![](images/screenshot7.png) ![](images/screenshot8.png)
![](images/screenshot9.png)

## Controls

B (the outer button) is the main button.

| Button | What it does |
|---|---|
| B | Start · next screen · show the whole speech bubble / turn the page |
| Up / Down | Sound on or off (sound screen) |
| B | Roll the die, then press again to stop it: that's your lane (1-6) |
| Right or B | Play again (score screen) |
| Left | Back to the title (score screen) |

Once Puck drops, it's all gravity and luck: sit back and watch him bounce.

## Scoring

- **Prize slots:** 1K · 2K · 8K · 0 · **25K** · 0 · 8K · 2K · 1K
- **Pop bumpers** +50 · **paddle wheels** +50 · **triangles** +15 · **slingshots** +75 · **pegs** +10
- **Spring pads** fire him back up the board for **BOING!** +200 (twice each per drop)
- **Sliding bars** +25: they knock him the way they're moving
- **Point lanes and chutes:** 50 to 500 for falling through
- **Candy** +100 each: rows along the long ramps, and a different scatter every drop
- **Drop targets:** knock down all three in a bank for +1000 and **X2**
- **The golden peg** (a different one every drop): +1000
- Land without touching the walls: +1000
- Every drop is different. Your best score is saved.

## Install

Load `release/PuckTheDuck.arduboy` (FX) or `release/PuckTheDuck-FX-C.arduboy` (FX-C) with any FX-aware uploader or cart builder (for example the Arduboy Cart
Builder, the Arduboy Web Flasher or the Arduboy-Python-Utilities). Or use the separate files, which are for the FX:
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
python3 puck.py       # Puck himself, facing you in his host suit: waving, blinking and talking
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

## Credits

Made by Jay Chugstein (jaychugstein). I didn't make the parts below. These people did, and I'm grateful to every one of them.

| What | Who | Licence |
| --- | --- | --- |
| [Arduboy2](https://github.com/MLXXXp/Arduboy2), including its small letters | Scott Allen, from the [Arduboy library](https://github.com/Arduboy/Arduboy) by Kevin Bates and others | BSD-3-Clause |
| [ArduboyFX](https://github.com/MrBlinky/ArduboyFX) | Mr.Blinky | CC0 |
| [ArduboyTones](https://github.com/MLXXXp/ArduboyTones) | Scott Allen | MIT |
| [Arduino AVR core](https://github.com/arduino/ArduinoCore-avr) | Arduino and its contributors | LGPL-2.1 |
| [Ardens](https://github.com/tiberiusbrown/Ardens), the emulator that runs the browser version | Peter Brown | [MIT](docs/ARDENS_LICENSE.txt) |
| [Noto](https://github.com/notofonts) lettering | Google, with Adobe for the CJK fonts | SIL Open Font License |

The [Arduboy](https://www.arduboy.com) was created by Kevin Bates. This is a fan-made game. It isn't made, approved or supported by Arduboy.

## License

MIT. See [LICENSE](LICENSE).
