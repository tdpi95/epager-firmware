# ePager

**English** · [Tiếng Việt](README.vi.md)

**Your phone's notifications on a small desk display.**

[![CI](https://github.com/tdpi95/epager-firmware/actions/workflows/ci.yml/badge.svg)](https://github.com/tdpi95/epager-firmware/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/tdpi95/epager-firmware)](https://github.com/tdpi95/epager-firmware/releases/latest) [![Contract](https://img.shields.io/badge/contract-0.18.0-blue)](contracts/protocol.md) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

ePager is open firmware for small ESP32-S3 desk displays. It shows your phone's notifications over Bluetooth LE and, while it waits, a clock with the weather, the room's temperature and humidity.

<p align="center">
  <img src="docs/images/paper-1.jpg" alt="ePager on the Waveshare e-paper board: clock, weather and room climate" width="32%">
  <img src="docs/images/paper-2.jpg" alt="Paper: Digital clock face" width="32%">
  <img src="docs/images/paper-3.jpg" alt="Paper: a notification card" width="32%">
</p>

<p align="center">
  <img src="docs/images/lcd-1.jpg" alt="ePager on the ostb-xiaozhi-3st LCD: clock and weather" width="32%">
  <img src="docs/images/lcd-2.jpg" alt="LCD: Big clock face" width="32%">
  <img src="docs/images/lcd-3.jpg" alt="LCD: a notification card" width="32%">
</p>

<p align="center"><sub>Top: the Waveshare ESP32-S3-ePaper-1.54 V2. Bottom: the ostb-xiaozhi-3st colour LCD.</sub></p>

<details>
<summary>More screens, rendered by the simulator</summary>
<br>

<table>
  <tr>
    <th>E-paper, 200 × 200</th>
    <th>Colour LCD, 296 × 240</th>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/images/screens/en/paper-clock.png" alt="Paper: clock, weather and room climate" width="200">
      <img src="docs/images/screens/en/paper-card.png" alt="Paper: a notification card" width="200">
    </td>
    <td align="center">
      <img src="docs/images/screens/en/lcd-clock.png" alt="LCD: clock and weather" width="296">
      <img src="docs/images/screens/en/lcd-card.png" alt="LCD: a notification card with the app icon" width="296">
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/images/screens/en/paper-face-digital.png" alt="Paper: Digital clock face" width="200">
      <img src="docs/images/screens/en/paper-face-big.png" alt="Paper: Big clock face" width="200">
    </td>
    <td align="center">
      <img src="docs/images/screens/en/lcd-face-digital.png" alt="LCD: Digital clock face" width="296">
      <img src="docs/images/screens/en/lcd-face-big.png" alt="LCD: Big clock face" width="296">
    </td>
  </tr>
</table>

<sub>Rendered by the simulator from the same UI code the boards run; regenerate with <code>tools/.venv/bin/python tools/readme_screens.py</code>.</sub>

</details>

## Features

- **iPhone without an app.** The board reads notifications through Apple's Notification Center Service (ANCS): pair it in Bluetooth settings and you are done.
- **Android** through the [ePager companion app](https://github.com/tdpi95/epager-app), which writes to ePager's own GATT service.
- **Notification cards** with app icons and emoji, and options to hide message text or mask numbers.
- **Clock faces:** Classic plus built-in Big and Digital (Minimal on the Paper, Night on the LCD), each with options; new faces install over Bluetooth.
- **Weather and time over Wi-Fi** (Open-Meteo, located by IP address or a city you set), set up from a hotspot the board opens with a QR code.
- **Updates over Wi-Fi.** Once a day the board checks [GitHub Releases](https://github.com/tdpi95/epager-firmware/releases) and asks before it installs; images are signed, and a bad update rolls back.
- **Quiet hours:** no new notifications in the window, and Bluetooth off to save battery; on an iPhone, what arrived overnight shows when it ends.
- **Battery-minded:** light sleep between events, a relaxed idle BLE link, and Wi-Fi only for the minutes it needs.
- **English and Vietnamese** UI, 12/24 h clock, °C/°F.

> [!NOTE]
> **Work in progress.** Both boards run the released firmware every day. The Android companion app is in [closed testing](#android-closed-testing). The clock-face gallery is still to come. See the [milestones](docs/MILESTONES.md) for what's planned.

## Supported boards

| Variant | Board | Display | Memory |
| --- | --- | --- | --- |
| `paper` | Waveshare ESP32-S3-ePaper-1.54 **V2** | 200 × 200 black-and-white e-paper, RTC, temperature/humidity sensor | 8 MB flash, 8 MB PSRAM |
| `lcd` | ostb-xiaozhi-3st | 296 × 240 colour LCD (landscape), CST816S touch | 16 MB flash, 8 MB PSRAM |

A **variant** is the product (UI and features); a **board** supplies pins, drivers and hardware settings. Other ESP32-S3 boards can plug into the shared code through `board_api`: see [Adding a board](docs/adding-a-board.md), and the [LCD board notes](docs/ostb-xiaozhi-3st.md) for an example of porting to a board with no schematic.

## Install

### From the browser

Open the [flashing page](https://tdpi95.github.io/epager-firmware/) in desktop Chrome or Edge, pick your board and click **Install**. It writes the current release over USB with Web Serial; nothing to install on your computer.

### From a release

Each [release](https://github.com/tdpi95/epager-firmware/releases) has a signed app image per board (`epager-<board_id>-<version>.bin`), a `manifest.json` and `SHA256SUMS`. Boards that already run ePager update themselves over Wi-Fi.

> [!IMPORTANT]
> Back up the stock firmware before the first flash: see the [recovery guide](docs/recovery.md). The **ostb-xiaozhi-3st has no BOOT key**; native USB is the only way back in, so read [LCD flashing and recovery](docs/recovery.md#7-lcd-ostb-xiaozhi-3st) first.

## Getting started

### Android closed testing

Use the same Google account for all three steps.

1. Join the [ePager Testers Google Group](https://groups.google.com/g/epager-testers).
2. [Opt in to the closed test on the web](https://play.google.com/apps/testing/one.tdpi.epager).
3. [Install ePager from Google Play](https://play.google.com/store/apps/details?id=one.tdpi.epager) on your Android phone.

### Pair your phone

With no phone paired, the board opens pairing mode by itself. To open it again:

| Board | Pairing mode |
| --- | --- |
| Paper | Hold **BOOT + PWR** for 1.5 s. |
| LCD | Wake the screen with a volume key, then hold **both volume keys** for 3 s. |

On an iPhone, open **Settings → Bluetooth**, pick `ePager-XXXX`, enter the six-digit code the board shows and allow **Share System Notifications**. Pairing mode closes after three minutes without activity.

### Connect to Wi-Fi

From the pairing screen, press **BOOT** briefly (Paper) or tap **Wi-Fi setup** (LCD). Join the hotspot the board shows (scan the QR code) and choose your network. Up to three networks are remembered.

### Controls

|  | Paper | LCD |
| --- | --- | --- |
| Notifications | **BOOT** on the clock; then BOOT / PWR = older / newer | Swipe down on the clock; volume keys = previous / next |
| Settings | **PWR** on the clock; BOOT / PWR = up / down, hold BOOT = select, hold PWR = back | Swipe up; tap a row, swipe right = back |
| Dismiss a card | — | Swipe down on the card |
| Sleep / power | Hold PWR 5 s = power off | Press both volume keys = screen off now |

## Build from source

Requires **ESP-IDF 5.5.5**. With ESP-IDF in `~/esp/esp-idf`:

```bash
. ~/esp/esp-idf/export.sh
idf.py -C variants/paper -B build/paper build
idf.py -C variants/lcd -B build/lcd build
```

Flash and watch the log (replace the port with yours):

```bash
idf.py -C variants/paper -B build/paper -p /dev/ttyACM0 flash monitor
```

The first build downloads LVGL and LittleFS from the ESP component registry. Use `-DEPAGER_BOARD=<folder under boards/>` with a fresh build directory to target another board, and `-DEPAGER_SIGN=ON` for a signed image ([signing](docs/recovery.md#4-signed-images-plan-d12-option-a)).

## Try it without hardware

The portable core and the UI also build for your computer, with a simulator that shows the screen in a window. You need **Python 3.12**, a C compiler, **CMake**, **Ninja** and **Tk** (ESP-IDF's `export.sh` provides CMake and Ninja).

```bash
python3 -m venv tools/.venv
tools/.venv/bin/pip install -r tools/requirements.txt

tools/.venv/bin/python tools/fake_board --view               # Paper
tools/.venv/bin/python tools/fake_board --view --board lcd   # LCD
```

Type `help` in the simulator's console, or `post vi` for a sample notification; the window also has a form for posting your own. The simulator can act as a real BLE peripheral (`--ble`) for testing a phone app. More in the [tools guide](tools/README.md).

## Development

Host tests use Unity with AddressSanitizer and UndefinedBehaviorSanitizer:

```bash
cmake -S tests/host -B build/host -G Ninja
cmake --build build/host
ctest --test-dir build/host --output-on-failure

tools/.venv/bin/pytest -q tools                   # end-to-end flows and golden images
tools/.venv/bin/python tools/contract_check.py    # contract and generated-file drift
```

Read [AGENTS.md](AGENTS.md) before contributing, by hand or with a coding agent: it has the conventions, the verified commands and the hardware rules.

### The app/firmware contract

This repository owns the [Bluetooth protocol](contracts/protocol.md) shared with the companion app. [`contracts/registry.json`](contracts/registry.json) holds every protocol number; code, schemas and test vectors are generated from it, and both the firmware and the app must pass the [shared vectors](contracts/test-vectors/). The spec changes first, then the code; every change bumps [`CONTRACT_VERSION`](contracts/CONTRACT_VERSION) and the [changelog](contracts/CHANGELOG.md).

### Porting a board with an AI agent

A coding agent with this checkout and your terminal can identify a board, back up its stock firmware and draft a port. Give it the exact model and revision, the USB port, any product links or schematics, and limits such as a case that must stay closed. Start from the [AI-assisted discovery workflow](docs/adding-a-board.md#ai-assisted-discovery): read-only probes first, a sourced bring-up plan, and no flashing without your go-ahead.

## Privacy and security

- Notifications stay in RAM, are never written to flash, and their content is kept out of logs.
- Pairing uses LE Secure Connections with a passkey; every write needs an encrypted, bonded link.
- The daily update check sends GitHub the board's public IP address and a user agent with the firmware version and board ID, nothing else. Turn it off with the `update.auto_check` setting. Nothing installs without a press on the board.
- Weather lookups go to Open-Meteo and ipinfo.io.

## Repository layout

```text
contracts/    Protocol spec, registry, schemas and shared test vectors
components/   Portable C core, shared LVGL UI and ESP-IDF glue
boards/       Board drivers, pin maps and the host simulator board
variants/     The paper and lcd ESP-IDF projects
tests/        Host unit tests and golden screen images
tools/        Simulator, test client, reference codec, generators, clock-face compiler, release tools
web/          Browser flashing page
docs/         Architecture, milestones, board notes, hardware checklist
```

## Documentation

- [Architecture and decisions](docs/PLAN.md) · [Milestones](docs/MILESTONES.md) · [Hardware checklist](docs/hw-checklist.md)
- [Adding a board](docs/adding-a-board.md) · [Flashing and recovery](docs/recovery.md) · [Flashing page](docs/flashing-page.md)
- [Clock face format](contracts/asset-formats.md) · [Release format](contracts/releases.md)
- [Python tools and simulator](tools/README.md)

## License

[MIT](LICENSE). Bundled fonts and test libraries keep their own licences: see `components/ui_common/fonts/LICENSE-*` and `tests/host/third_party/`.
