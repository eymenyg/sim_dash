# How to use the software

## 1. Set up your game

Go to the [Releases](../../releases/latest) page and download the latest release ZIP for your game.

### BeamNG.drive
Download `hyundai_dash_v1_bng_<date>.zip` and copy it to:
```
C:\Users\<username>\AppData\Local\BeamNG\BeamNG.drive\current\mods
```

### ATS / ETS2
1. Install [ETS2 Telemetry Server](https://github.com/Funbit/ets2-telemetry-server?tab=readme-ov-file#installation) and run it.
2. Under **Network Interfaces**, select **Loopback Pseudo-Interface 1** — the server IP should be `127.0.0.1`.

### Assetto Corsa
Requires [Content Manager](https://acstuff.club/app/) and [Custom Shaders Patch](https://acstuff.club/patch/).
Download `hyundai_dash_v1_ac_<date>.zip` and install it through Content Manager, or extract it directly to your game folder.

---

## 2. Find your Arduino's COM port

1. Open **Device Manager** in Windows.
2. Expand **Ports (COM & LPT)**.
3. Unplug and replug the Arduino — the port that disappears and reappears is the one you need (e.g. `COM3`).

---

## 3. Run the software

1. Download `hdv1_gui_<date>.exe` from the [Releases](../../releases/latest) page.
2. Run it, select your game and COM port, then click **Start**.

---

## (Optional) Building the executable yourself

1. Install [Python](https://www.python.org) — check **Add Python to PATH** during installation.
2. Install dependencies:
   ```
   pip install pyserial pyinstaller requests
   ```
3. From the repo root, run the release script:
   ```
   python scripts/create_release.py
   ```
4. The built `hdv1_gui.exe` and game ZIPs will be in the `release/` folder.
