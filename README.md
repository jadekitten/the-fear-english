# The Fear (PS2) - English Translation Patch

English fan translation for **The Fear** (*ザ・フィアー*, PlayStation 2, Enix / Digital Frontier, 2001), a four-disc live-action horror adventure. `SLPM-65040` to `SLPM-65043`.

## What's translated

- **All spoken scenes:** 4,141 subtitle lines in 1,136 movies. In the scenes seen through the camcorder, the subtitles sit above its time counter.
- **All on-screen text:** menus, items, books, letters, notes, room names, the quiz, story summaries, character profiles, the scene list and the memory card messages.
- **Pictures:** help screens, the fiction notice, voice credits, name plates, the notebook, the disc-change messages and the button hints.
- **Title cards** in the opening and in the extra movie, and the name of the save file.

The original Japanese sound is unchanged.

## Debug menu

The developers' debug menu is still in the program, but the finished game never opens it. This patch brings it back, in English:

- During play (not while a movie is running), hold **L1 + R1** and press **Select**.
- **Up / Down** chooses an entry, **Left / Right** changes its value, **Circle** runs it, **Cross** closes the menu.
- After **Go to Room**, close the menu and turn left or right: the new room appears then.

It also has entries to play movies, give items, set the story progress, skip movies and more. Some entries were never finished by the developers, so save first.

## Known limits

- The translation is machine-made with AI help: the Japanese speech was turned into text by speech recognition, then translated from that text together with the scene. Nobody has checked every line by ear, so expect some mistakes. Corrections are welcome.
- One short exchange in `S135_0` (about 1:57 to 2:04) could not be made out and has no subtitle.
- Tested in PCSX2: all four discs start. On disc 1 the opening, first scenes, menus and debug menu work. Saving works, and the save loads after a restart. Changing discs works: a disc 1 save loaded from disc 2 asked for disc 1, refused the wrong disc and went on with the right one.
- **Not tested:** reaching the end of a disc in the story, a complete playthrough, and a real PlayStation 2.

## Files you need

Your own copies of the four Japanese discs, as `.iso`:

| Disc | Size in bytes | MD5 | SHA-256 |
|---|---|---|---|
| 1 | 4,634,607,616 | `04f41d29a6ef5428d0bce1cd3d363272` | `e8b49ec0071c09056ff65167cca54f31b152d41a7dcb4fc2f2bb50a4e593f6d6` |
| 2 | 4,651,089,920 | `9b4b3b1fea35e14e349c1683f795d040` | `14a8704cfd3301de7dea9bec463addef3dc6557f2282914f718ee19ce5798b57` |
| 3 | 4,687,822,848 | `7919eb76a457e5104755def073258e60` | `07aff23498ac57290b84cc5f28ceb68e33c516e4b5a00b6bf6b07a8538febf6b` |
| 4 | 4,252,729,344 | `14fd67ceb1d34d6ca0cdfd9ada4f9872` | `83092f3b54b46890674ba74fbb0adf5b36818df187bf6c5062dfe2e32470f0e1` |

## Option 1: ready-made patches

Get the patches from the [Releases](../../releases) page, one for each disc. They add up to about 4.1 GB, because the movies were encoded again with subtitles.

- **With a window:** open [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher/releases), choose the Japanese disc as the original file and the `.xdelta` for the same disc as the patch, then apply.
- **Command line:**
  ```
  xdelta3 -d -s "Fear, The (Japan) (Disc 1).iso" "TheFear-EN-v1.1-Disc1.xdelta" "The Fear (English) (Disc 1).iso"
  ```

Do this for all four discs. The results should be:

| Disc | Size in bytes | MD5 | SHA-256 |
|---|---|---|---|
| 1 | 4,634,607,616 | `931e99d2d9e3d2e8457a49b83753890e` | `6f57facd7ef5c7be99a26020f0a86414fdb1a8d0434b17c8bbbccb7d7a732d8f` |
| 2 | 4,651,089,920 | `4135c5b0ada5a69275d41311d2046194` | `c990038b5d464f1cd2899e498a435911a0d2f649f1d1ea3d2907431bfeb96653` |
| 3 | 4,687,822,848 | `875bb20e0d15c06541d0070fa3d53bd5` | `ea2149956856d6a86beef48f2bbaabe2aedc9aaff86b1131bbc07d37c563c229` |
| 4 | 4,252,729,344 | `d9334b38b7e5aa679ecc940d2668a22c` | `0c0ed67554f43679a902480967b045edd99627e31a241ff706d88586fcf97a0e` |

## Option 2: build it yourself

This repository holds no game files, only the patcher and the English script. You need Windows (the text uses Windows fonts), Python 3.10 or newer, and `ffmpeg` in `PATH`.

```
pip install -r requirements.txt
python patch_iso.py "Fear, The (Japan) (Disc 1).iso" -o "The Fear (English) (Disc 1).iso"
```

Run it once for each disc. Add `--text-only` to translate the menus and pictures without the movie subtitles.

| File | What it does |
|---|---|
| `patch_iso.py` | the patcher |
| `data/subtitles_en.json` | every subtitle line, with its timing |
| `fear_patcher/ui_text.py` | all other English text |
| `fear_patcher/banks.py`, `pictures.py`, `textures.py`, `ipu.py` | text and picture redrawing |
| `fear_patcher/movies.py`, `pss_muxer.py` | subtitles and movie rebuilding |
| `fear_patcher/debug_menu.py` | the debug menu code and save title |

## Changes

- **1.1:** fixes a freeze: in version 1.0 a movie could stop at its end and the game would not go on. The disc-change messages and button hints are now in English too.
- **1.0:** first release.

## Notes

An unofficial fan project, not connected with the game's makers. The Fear is the property of its owners. Please use your own copy of the game. The patcher's code is under the MIT license.
