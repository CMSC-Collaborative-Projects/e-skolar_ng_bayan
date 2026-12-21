# About `e-skolar ng Bayan`

<img alt="Screenshot 2026-12-21 154801" src="https://github.com/user-attachments/assets/ef25fbb4-ec4b-4fc2-8620-8e4a1f99e8b0" />

# Creators
- Keith Ashly M. Domingo
- Eryl Aspera
- Mae Maricar Yap

**Date: January 9, 2024**

---

# Description

`e-skolar ng Bayan` is a text-based survival simulator built with Python and Tkinter, set in the life of a UP Visayas student. Navigate through 50 days of university life, making choices that affect your Health, Mood, Money, Studies, and Social Life. Every decision matters — balance your stats wisely or face the consequences of dormitory life, academic pressure, and the chaos of being an Iskolar ng Bayan.
```
This program was made as the CMSC 11 Introduction to Computer Science Final Project.
```
---

# Features

**`e-skolar ng Bayan`** offers a rich variety of events and mechanics that simulate student life:

**Stats**
- Five stats define your student life: `Health`, `Mood`, `Money`, `Studies`, and `Social Life`, each ranging from 1 to 10. Every choice you make will affect one or more of these stats, so manage them wisely.

**Events**
- Across 50 days, a wide variety of events will challenge your decision-making:
  1. `Story Events` are fixed events that happen on specific days such as the Org Fair, UPbeat, Lantern Parade, and Birthday.
  2. `Random Events` are everyday occurrences like going to Bangs, pulling an all-nighter, group work, and more.
  3. `Challenge Events` occur every 10 days and directly test one of your five stats, rewarding or punishing all other stats based on the outcome.
  4. `Bad Events` creep into the random pool when any stat drops too low, making recovery harder the more you neglect yourself.
  5. `Stat Blocker Events` trigger when any stat reaches maximum, knocking it back down to keep things balanced.

**Game Over**
- Neglect too many stats and the game may end early. The more stats that fall critically low, the higher the chance a Game Over event replaces your next day.

**Give Up**
- At any point you can choose to restart, but the game will make sure you really mean it before letting you go back to the main menu.

---

# Controls

- `Keyboard` — Type your answer letter (A, B, C, D, or E) into the answer box and press **SEND** to confirm your choice.
- `Mouse` — Hover over stat icons to see descriptions. Hover over the event image for a zoomed-in view.

---

# Getting Started

## Dependencies

Before running the game, make sure you have the following installed:

**1. Python (Official Installer)**
- Download from [python.org/downloads](https://python.org/downloads)
- During installation, **check "Add Python to PATH"** at the bottom of the first screen — this is critical
- Verify installation by opening a terminal and running:
```bash
python --version
```

**2. Required Libraries**
- Install both dependencies via pip:
  
```bash
pip install Pillow playsound
```

> **Important:** `winsound` (used for background music) is a built-in Windows-only module and requires the **official Python from python.org**. MSYS2/MinGW Python will not work.

## Running the Game

1. Clone or download the repository
2. Make sure the `Elements/` folder (containing all graphics and audio assets) is in the same directory as the `.py` file
3. Open a terminal in the game folder and run:
   
```bash
python E-skolar_ng_Bayan.py
```

---

# File Structure
```
Final Code/
├── E-skolar_ng_Bayan.py
└── Elements/
    ├── Graphics/   ← All .png and .ico image assets
    └── Audios/     ← All .wav and .mp3 audio assets
```

---

# Limitations and Known Issues
- **(Platform) Windows Only:** The game uses `winsound` for background music, which is exclusive to Windows. The game cannot run on macOS or Linux.
- **(Audio) playsound Conflicts:** In rare cases, overlapping sound effects may cause audio stuttering due to `playsound` and `winsound` running simultaneously.
- **(Event) Random Challenge Selection:** The challenge event for every 10th day is selected once at the start of the session, meaning the same challenge could repeat if the game is not restarted.

---

# Graphics and Tools
- Tkinter (Python built-in GUI framework)
- Pillow (Image handling and resizing)
- Audacity: [Audacity](https://audacityteam.org)

---

# Credits

Sprites and UI assets were custom-built by the creators.\
Background music credit goes to **Eric Beronio** for the *"UP Naming Mahal 8-bit Arrangement"*.

---

# License
- This game was created as a final project for CMSC 11 - Fundamentals of Computer Science (Komsai).
- Sprites were custom built by the creators and are free for personal, non-commercial use.
- **All credits for music and inspiration go to their respective owners.**
