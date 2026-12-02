# Character Series

Original illustrated character series for Instagram reels, in a layered paper-cut style.
The illustrations were generated in ElevenLabs, and the sheets and videos were assembled locally.

## 1. Kesarpur Karyalay (village panchayat comedy)

A reluctant Sachiv, a small panchayat office, and a village that slowly becomes home.
The names, faces and storylines are our own. Only generic job titles (Sachiv ji, Pradhan ji, Up-Pradhan, Pradhan-pati, Sahayak) are used.

| Sheet | File |
|---|---|
| Group character bible v3 (grounded) | `kesarpur/sheets/Kesarpur_Character_Sheet.jpg` / `.pdf` |
| 01 · Nikhil · Sachiv ji | `kesarpur/sheets/CharSheet_01_Sachiv_ji.jpg` / `.pdf` |
| 02 · Dhaniram (rival) | `kesarpur/sheets/CharSheet_02_Dhaniram.jpg` / `.pdf` |
| 03 · Ramesh ji · Pradhan-pati | `kesarpur/sheets/CharSheet_03_Ramesh_ji.jpg` / `.pdf` |
| 04 · Kamla Devi · Pradhan ji | `kesarpur/sheets/CharSheet_04_Kamla_Devi.jpg` / `.pdf` |

Still to do: individual sheets for Bablu (Up-Pradhan), Chhotu (Sahayak) and Guddi. After that, update the group bible with the new designs.

### Files
- `chars.py`: group cast data (main and supporting cast)
- `sheets.py`: per-character sheet data (outfit, palette, traits, lines, drawing rules)
- `img/`: illustrations
  - `*_model.png`: per-character model sheets
  - `main.png`, `support.png`: lineups
  - `m*.png`, `s*.png`: card crops
  - `v2/`: earlier colourful version
- `build_sheet.py`, `build_single.py`, `render.js`: HTML → PNG/PDF builders

### Rebuild
```bash
cd kesarpur
python3 build_sheet.py                                   # -> sheet.html
python3 build_single.py img/kamla_model.png CharSheet_04_Kamla_Devi kamla
node render.js "$PWD/CharSheet_04_Kamla_Devi.html" "$PWD/CharSheet_04_Kamla_Devi"   # -> .png + .pdf
```
Requirements: Python 3, Node and Playwright (Chromium), and the Inter font at `/usr/share/fonts/opentype/inter/`.
The sheet keys are `sachiv`, `dhaniram`, `ramesh` and `kamla`.

## 2. Sharma Office series

### Ep 3 · Salary Day
A 35s vertical reel (1080×1920): `sharma_office/ep3_salary_day/Sharma_Ep3_Salary_Day.mp4`.

The images, voice-over, music and SFX are in `assets/`. `build.py` assembles the reel with ffmpeg, using Ken Burns zoom, text overlays and synthetic SFX:
```bash
cd sharma_office/ep3_salary_day && python3 build.py
```
