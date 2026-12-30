# Prudhvi Cheat Codes for GTA (Vice City)

A clean, zero-injection **Ctrl-shortcut cheat system** and printable reference sheet for **Grand Theft Auto: Vice City (PC)** ? mapping all **57 native cheat codes** to fast global keyboard shortcuts.

> **Disclaimer:** This repository contains **only** the Python cheat-launcher scripts and cheat-code reference docs. No copyrighted GTA: Vice City game files, executables, assets, or third-party DLL mods are included. You must own a copy of GTA: Vice City for PC.

## Download

- **[Download `Prudhvi-Cheat-Codes-For-GTA-v1.0.zip`](https://github.com/rockstar-prudhviraj/prudhvi-cheat-codes-for-gta/releases/latest/download/Prudhvi-Cheat-Codes-For-GTA-v1.0.zip)** — ready-to-extract package (scripts + launcher + 2-page printable PDF & TXT cheat sheets)
- [View all releases](https://github.com/rockstar-prudhviraj/prudhvi-cheat-codes-for-gta/releases)

---

## Features

- **All 57 native PC cheat codes** mapped to unique, conflict-free shortcuts:
  - **26 ?** `Ctrl + Letter` (most popular cheats)
  - **10 ?** `Ctrl + Number` (weapons, weather, world, skins)
  - **21 ?** `Ctrl + Shift + Letter` (outfits, skins & extra cheats)
- **Zero game modification / zero DLL injection:** Uses standard Win32 `RegisterHotKey` and hardware-scan-code `SendInput` (compatible with both **v1.0** and **v1.1**).
- **Clean dark GUI:** Search bar, category filter, one-click activate, copy code button, custom code sender, and toggleable global hotkeys.
- **Fullscreen audio feedback:** Optional short confirmation beep when a cheat is sent (high tone = sent, low tone = game not running).
- **One-click auto-launcher:** `LaunchVC_With_Cheats.bat` opens both the cheat system and `gta-vc.exe` together.
- **Printable cheat sheets:** Neat 2-page A4 PDF and plain-text copy inside [`docs/`](docs/).

---

## What's Included

| File | Purpose |
| :--- | :--- |
| [`VC_Cheat_System.pyw`](VC_Cheat_System.pyw) | Main Python GUI & Win32 hotkey engine (all 57 cheats) |
| [`LaunchVC_With_Cheats.bat`](LaunchVC_With_Cheats.bat) | Launches `VC_Cheat_System.pyw` and `gta-vc.exe` together |
| [`Open_Cheat_System.bat`](Open_Cheat_System.bat) | Opens only the cheat system (if the game is already running) |
| [`CheatCodes_VC.txt`](CheatCodes_VC.txt) | Reference text list of all 57 cheat codes |
| [`docs/GTA_Vice_City_Cheat_Shortcuts.pdf`](docs/GTA_Vice_City_Cheat_Shortcuts.pdf) | Neat, printable 2-page A4 PDF cheat sheet |
| [`docs/GTA_Vice_City_Cheat_Shortcuts.txt`](docs/GTA_Vice_City_Cheat_Shortcuts.txt) | Plain-text shortcut cheat sheet |

---

## Requirements

- **Windows 10 / 11**
- **Python 3.8+** (with Tkinter included ? standard installer from [python.org](https://www.python.org/downloads/))
- **Grand Theft Auto: Vice City (PC)** installed locally

---

## How to Use

### 1. Copy the files into your game folder
Download this repository (Code ? Download ZIP, or `git clone`) and copy these 4 files into your **GTA: Vice City** installation folder (the same folder that contains `gta-vc.exe`):
- `VC_Cheat_System.pyw`
- `LaunchVC_With_Cheats.bat`
- `Open_Cheat_System.bat`
- `CheatCodes_VC.txt`

### 2. Launch the game with cheats
- **Option A (Recommended):** Double-click **`LaunchVC_With_Cheats.bat`** ? it starts the cheat system and then launches `gta-vc.exe` automatically.
- **Option B (Game already open):** Double-click **`Open_Cheat_System.bat`**.

Wait until the status in the top-right shows **`? Connected to gta-vc.exe`** and the bottom bar shows **`All 57/57 in-game Ctrl hotkeys active!`**.

### 3. Activate cheats during gameplay
- **Via hotkey:** Press any shortcut below while playing (no Enter needed). A short beep confirms it was sent.
- **Via GUI:** Search or pick a cheat in the window and **double-click** it (or press **Enter** / **Activate Selected Cheat**).
- **Custom code:** Type any code into the bottom-right box and click **Send Custom**.

---

## Optional: Auto-Launch from Your Desktop Icon

To make your Desktop GTA Vice City shortcut automatically open `LaunchVC_With_Cheats.bat` (with the original game icon and no flashing console window):

1. Right-click your Desktop **GTA Vice City** shortcut ? **Properties**.
2. Set **Target** to:
   ```text
   "C:\path\to\Grand Theft Auto Vice City\LaunchVC_With_Cheats.bat"
   ```
3. Set **Start in** to:
   ```text
   "C:\path\to\Grand Theft Auto Vice City"
   ```
4. Set **Run** to **Minimized**.
5. Click **Change Icon?** ? browse to `gta-vc.exe` inside your game folder ? click **OK** ? **Apply**.

> **Note:** Launching `gta-vc.exe` directly from File Explorer bypasses the shortcut. Always launch from your updated Desktop icon (or `LaunchVC_With_Cheats.bat`).

---

## All 57 Cheat Code Shortcuts

> Printable copies: [PDF (2-page A4)](docs/GTA_Vice_City_Cheat_Shortcuts.pdf) ? [Plain Text](docs/GTA_Vice_City_Cheat_Shortcuts.txt)

### Health & Armor (4)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+H` | `ASPIRINE` | Full Health (also repairs current vehicle) |
| `Ctrl+A` | `PRECIOUSPROTECTION` | Full Armor |
| `Ctrl+Shift+S` | `ICANTTAKEITANYMORE` | Commit Suicide |
| `Ctrl+Shift+E` | `CERTAINDEATH` | Smoke a cigarette |

### Weapons (3)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+1` | `THUGSTOOLS` | Weapon Set 1 (Light / Thug weapons) |
| `Ctrl+2` | `PROFESSIONALTOOLS` | Weapon Set 2 (Medium / Professional weapons) |
| `Ctrl+3` | `NUTTERTOOLS` | Weapon Set 3 (Heavy / Minigun, RPG, etc.) |

### Wanted & Law (3)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+L` | `LEAVEMEALONE` | Clear / Lower Wanted Level |
| `Ctrl+U` | `YOUWONTTAKEMEALIVE` | Raise Wanted Level (+2 stars) |
| `Ctrl+Shift+C` | `CHASESTAT` | Show Media Attention Level (at 2+ stars) |

### Vehicles (20)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+T` | `PANZER` | Spawn Rhino Tank |
| `Ctrl+S` | `GETTHEREFAST` | Spawn Sabre Turbo |
| `Ctrl+R` | `GETTHEREVERYFASTINDEED` | Spawn Hotring Racer |
| `Ctrl+Q` | `GETTHEREAMAZINGLYFAST` | Spawn Hotring Racer #2 |
| `Ctrl+V` | `TRAVELINSTYLE` | Spawn Bloodring Banger |
| `Ctrl+Shift+G` | `GETTHEREQUICKLY` | Spawn Bloodring Banger (alt) |
| `Ctrl+D` | `THELASTRIDE` | Spawn Romero's Hearse |
| `Ctrl+C` | `ROCKANDROLLCAR` | Spawn Love Fist Limo |
| `Ctrl+J` | `RUBBISHCAR` | Spawn Trashmaster |
| `Ctrl+K` | `BETTERTHANWALKING` | Spawn Caddy (Golf Cart) |
| `Ctrl+W` | `SEAWAYS` | Cars drive on water (toggle) |
| `Ctrl+F` | `COMEFLYWITHME` | Cars fly / low gravity (toggle) |
| `Ctrl+G` | `GRIPISEVERYTHING` | Perfect handling & car jump (horn) (toggle) |
| `Ctrl+B` | `BIGBANG` | Blow up all nearby vehicles |
| `Ctrl+I` | `WHEELSAREALLINEED` | Invisible cars / wheels only (toggle) |
| `Ctrl+N` | `GREENLIGHT` | All traffic lights stay green |
| `Ctrl+P` | `AHAIRDRESSERSCAR` | All traffic turns pink |
| `Ctrl+X` | `IWANTITPAINTEDBLACK` | All traffic turns black |
| `Ctrl+Shift+A` | `AIRSHIP` | Fast boats can fly (toggle) |
| `Ctrl+Shift+B` | `LOADSOFLITTLETHINGS` | Bigger wheels on sports cars (toggle) |

### Weather & Time (8)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+E` | `APLEASANTDAY` | Sunny / clear weather |
| `Ctrl+4` | `ALOVELYDAY` | Very sunny weather |
| `Ctrl+5` | `ABITDRIEG` | Cloudy / overcast weather |
| `Ctrl+O` | `CATSANDDOGS` | Stormy / rainy weather |
| `Ctrl+6` | `CANTSEEATHING` | Foggy weather |
| `Ctrl+7` | `LIFEISPASSINGMEBY` | Speed up game clock |
| `Ctrl+Y` | `ONSPEED` | Faster gameplay speed |
| `Ctrl+Z` | `BOOOOOORING` | Slower gameplay speed |

### World & Traffic (7)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+M` | `FANNYMAGNET` | Women follow Tommy (toggle) |
| `Ctrl+8` | `FIGHTFIGHTFIGHT` | Pedestrian riot |
| `Ctrl+9` | `OURGODGIVENRIGHTTOBEARARMS` | Pedestrians carry weapons |
| `Ctrl+Shift+M` | `MIAMITRAFFIC` | Aggressive drivers |
| `Ctrl+Shift+N` | `NOBODYLIKESME` | Pedestrians attack Tommy |
| `Ctrl+Shift+W` | `CHICKSWITHGUNS` | Women carry weapons |
| `Ctrl+Shift+H` | `HOPINGIRL` | Nearby pedestrians hop in your car |

### Outfits & Skins (10)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+0` | `STILLLIKEDRESSINGUP` | Change player skin randomly |
| `Ctrl+Shift+L` | `LOOKLIKELANCE` | Play as Lance Vance |
| `Ctrl+Shift+Y` | `MYSONISALAWYER` | Play as Ken Rosenberg |
| `Ctrl+Shift+K` | `ILOOKLIKEHILARY` | Play as Hilary King |
| `Ctrl+Shift+J` | `ROCKANDROLLMAN` | Play as Jezz Torrent (Love Fist) |
| `Ctrl+Shift+O` | `ONEARMEDBANDIT` | Play as Phil Cassidy |
| `Ctrl+Shift+I` | `IDONTHAVETHEMONEYSONNY` | Play as Sonny Forelli |
| `Ctrl+Shift+F` | `FOXYLITTLETHING` | Play as Mercedes Cortez |
| `Ctrl+Shift+V` | `WELOVEOURDICK` | Play as Dick (Love Fist) |
| `Ctrl+Shift+R` | `CHEATSHAVEBEENCRACKED` | Play as Ricardo Diaz |

### Fun & Misc (2)

| Shortcut | Cheat Code | Effect |
| :--- | :--- | :--- |
| `Ctrl+Shift+D` | `DEEPFRIEDMARSBARS` | Tommy becomes fat |
| `Ctrl+Shift+P` | `PROGRAMMER` | Tommy gets skinny arms & legs |

---

## Good to Know & Troubleshooting

- **No money cheat:** GTA: Vice City has **no built-in money cheat**.
- **San Andreas codes don't work:** Codes like `HESOYAM`, `AEZAKMI`, `BAGUVIX`, `FULLCLIP`, or `ROCKETMAN` do not exist in Vice City.
- **Hotkey already in use:** If another app (overlay, screenshot tool, clipboard manager) reserves a shortcut, the bottom status bar reports which ones were skipped; you can still double-click those cheats in the GUI.
- **Ctrl shortcuts in other apps:** While the cheat window is open with hotkeys enabled, `Ctrl+C`, `Ctrl+V`, `Ctrl+S`, etc. trigger cheats globally instead of copy/paste/save. Uncheck **Enable All 57 In-Game Hotkeys** (or close the window) when not playing.
- **Avoid double-launching:** `VC_Cheat_System.pyw` does not use a single-instance lock, so don't open `LaunchVC_With_Cheats.bat` twice while the cheat window is already running.
- **Python not found:** `LaunchVC_With_Cheats.bat` checks `pythonw` on `PATH` and falls back to `%LOCALAPPDATA%\Programs\Python\Python313\pythonw.exe`. If you use a different Python path or version, make sure `pythonw.exe` is added to your `PATH` (or edit line 6 of the `.bat` file).
- **Exact Vice City spellings:** `ABITDRIEG` (cloudy weather) and `BOOOOOORING` (5 O's, slow gameplay) are intentionally spelled this way to match the original game.
