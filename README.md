# The Fear (PS2) - English Translation Patch

English fan translation for **The Fear** (*ザ・フィアー*, PlayStation 2, Enix / Digital Frontier, 2001), a four-disc live-action horror adventure. `SLPM-65040` to `SLPM-65043`.

## What's translated

- **All spoken scenes:** 4,141 subtitle lines in 1,136 movies. In the scenes seen through the camcorder, the subtitles sit above its time counter.
- **All on-screen text:** menus, items, books, letters, notes, room names, the quiz, story summaries, character profiles, the scene list and the memory card messages.
- **Pictures:** help screens, the fiction notice, voice credits, name plates and the notebook.
- **Title cards** in the opening and in the extra movie, and the name of the save file.

The original Japanese sound is unchanged.

## Debug menu

The developers' debug menu is still in the program, but the finished game never opens it. This patch brings it back, in English:

- During play (not while a movie is running), hold **L1 + R1** and press **Select**.
- **Up / Down** moves, **Cross** closes the menu.

It can take you to any room, play movies, give items, set the story progress, skip movies and more. Some entries were never finished by the developers, so save first.

## Known limits

- The translation is machine-made with AI help: the Japanese speech was turned into text by speech recognition, then translated from that text together with the scene. Nobody has checked every line by ear, so expect some mistakes. Corrections are welcome.
- One short exchange in `S135_0` (about 1:57 to 2:04) could not be made out and has no subtitle.
- Tested in PCSX2: all four discs start, and the opening, first scenes, menus and debug menu work on disc 1. **Not tested:** changing discs during the game, making a save, a complete playthrough, and a real PlayStation 2.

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
  xdelta3 -d -s "Fear, The (Japan) (Disc 1).iso" "TheFear-EN-v1.0-Disc1.xdelta" "The Fear (English) (Disc 1).iso"
  ```

Do this for all four discs. The results should be:

| Disc | Size in bytes | MD5 | SHA-256 |
|---|---|---|---|
| 1 | 4,634,607,616 | `bb2e27daabe6329dff7c8cab6d8d5cf2` | `a9abcde5cd696a9c886f5e1e11b186eb9a8959cd3a8105ab954a25c26bbb8cfa` |
| 2 | 4,651,089,920 | `a0650efe9c5cfc10d0b7bf64792947d7` | `5a98620c6d3207494c5b1bc78690a509c93fbd3b9de82b79fd4c54cb46eb49f1` |
| 3 | 4,687,822,848 | `5da8d4f6f32dead560ee42fc4c156699` | `0084e07edae45a9210c2313a76671e993791aaf98620147c865275fd2f1dae9c` |
| 4 | 4,252,729,344 | `2ee2c8105f7d7c858352e025b145a5b3` | `bcb006b8243c5c7a69831b6ce7b385b0df7642b9c8936c2652c913a8990bd3d9` |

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
| `fear_patcher/banks.py`, `pictures.py`, `ipu.py` | text and picture redrawing |
| `fear_patcher/movies.py`, `pss_muxer.py` | subtitles and movie rebuilding |
| `fear_patcher/debug_menu.py` | the debug menu code and save title |

## Notes

An unofficial fan project, not connected with the game's makers. The Fear is the property of its owners. Please use your own copy of the game. The patcher's code is under the MIT license.
