# UV-5R Mini custom firmware

**Last updated: December 21, 2026** · Current build: **N45**

## What's new

**December 21, 2026 (N45; the last release was N39)**

New:

- **Airband receive:** 108-136 MHz AM in the VFO, stored channels and scan, receive only ([#7](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/7), [#8](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/8)). Thanks to
  lllSANTOSlll for the patch it is based on.
- **Single channel view:** `SETTINGS` → `DISPLAY` → `VIEW` → `SINGLE` shows only the channel you're on, with its name or
  frequency at double size, and locks `A/B` ([#10](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/10), [#12](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/12)).
- **TEXT Device ID:** set a name under `SETTINGS` → `SYSTEM` → `DEVICE ID`, and every message you send ends with it, like
  `ON MY WAY -KYLE`. See [Device ID](#device-id).
- **Battery voltage:** `SETTINGS` → `SYSTEM` → `BATTERY` shows volts next to the bars ([#4](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/4)).
- **You can go back to the factory firmware** ([#8](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/8)). See
  [Back to the factory firmware](#back-to-the-factory-firmware).

Fixed:

- **The battery gauge reads full again.** A charged battery used to stop at 3 of 5 bars ([#1](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/1), [#4](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/4), [#5](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/5)).
- **Plugging in a headset no longer makes the radio transmit.** A press on PTT now has to last 0.2 seconds, so wait a beat
  before you speak.
- **No more hearing the channel next door:** a strong signal 12.5 kHz away no longer pulls the receiver onto it, and
  narrow mode now uses a tighter filter than wide.
- **Flashing that ended in `RESULT 0x88`** ([#6](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/6)): on some V0.05 radios the update was sent in full and then refused,
  leaving the screen dark. The image no longer triggers that check. Nobody has confirmed this on an affected radio yet;
  see [Troubleshooting](#troubleshooting).

Changed:

- **Louder microphone:** the `MIC GAIN` default is 55 instead of the radio's factory value (35 on the test radio). If you
  changed the setting yourself, yours is kept. `CAL` in the same menu is your radio's factory value.
- **The flashing tool** continues a failed update at a slower, safer speed, has a `--loader-baud 9600` option, and explains
  `RESULT 0x88`.
- **This page:** Linux and macOS steps, the channel CSV format, and the radios people have reported working.

**Updating a radio that already has this firmware:** see [Updating to a newer build](#updating-to-a-newer-build). Your
settings, channels and messages stay.

Free, open-source replacement firmware for the **Baofeng UV-5R Mini** (the 5 W model with the 1.44" colour
screen). It brings the apps and look of the [UV-5RM custom firmware](https://github.com/sophiel-meow/bf-5rh-firmware-open)
to the Mini, rewritten in C for the Mini's processor.

> **Read this first.** Flashing replaces the factory firmware. You can only go back with a copy of Baofeng's V0.05 file,
> which isn't included here. It is made for one kind of radio (model `NRFB`, firmware V0.05, hardware V1.7); see
> [Check your radio first](#check-your-radio-first). A failed flash can leave the radio unusable. You use this entirely
> at your own risk. You are responsible for transmitting only where you are licensed to.

## What you get

| | |
|---|---|
| **Radio** | VFO A/B and 1000 channels, airband receive 108-136 MHz in AM (receive only), direct frequency entry, receive CTCSS/DCS, transmit tone, repeater shift/offset, wide/narrow, HIGH/LOW power from the radio's own calibration, time-out timer |
| **Scan** | Hold `#`: scans the stored channels (or the VFO band). Stops on a signal and resumes after it ends |
| **Apps** (`MENU`) | **TEXT** (short messages between radios, with delivery confirmation and an optional name at the end; talks to the UV-5RM custom firmware and adjusts for the small frequency difference between radios), **SEARCH** (finds a nearby transmitter's frequency and tone), **SCANQT** (reads the tone on your frequency), **FOX HUNT** (signal meter and rough distance) |
| **Settings** (`MENU` → `SETTINGS`) | Current channel (incl. save the VFO as a named channel, delete a channel), all channels, audio (roger beep, squelch tail), display (one or two channels on screen, screen time-out, key lock), programmable keys, TX band lock |
| **Battery** | 5-bar gauge at the top right, using the radio's own factory calibration, and volts in the settings; warns at 1 bar and when it needs charging |
| **Look** | Blue Angel theme, harp start-up chime, screen turns off after 10 s without a key (adjustable) |
| **PC** | `UV_Channels.html` reads and writes channels and bands in Chrome or Edge |

## Check your radio first

Both of these must match before you flash:

1. **Model:** hold `8` while switching the radio on. The screen must show `5RMINI NRFB`
   or `5MINI NRFB`. The `NRFB` part is what matters: a radio that shows only `NRF` is a different kind. Don't flash it.
2. **Firmware version:** in the factory menu, open **Radio Info**. It must show **Firmware V0.05** (Hardware V1.7).

| Factory firmware | Status |
|---|---|
| **V0.05** | **Confirmed** by several users (see below) |
| V0.04 | **Not verified with N45.** A user reports running their own modified N39 on it. Try it at your own risk, with no guarantee (see below) |
| Anything else | Unknown. Don't flash |

Why the version matters: the update only rewrites the radio's program. The sounds and configuration data stay where
the factory firmware put them, and this image is laid out for **V0.05**. V0.04 keeps the same data 48 bytes earlier.

**V0.04 radios:** a user reports getting N39 to run on one `NRFB` V0.04 / V1.7 radio, using a version of the file they
repackaged themselves. That file isn't from this project and hasn't been checked here. N45 hasn't been tried on a V0.04
radio, so we can't say whether it works. If you try it, you do so at your own risk and with no guarantee: the radio could
be left with a dark screen. Please report what happened so others know.

### Radios reported working

| Radio | Factory firmware | Hardware | Build | Reported in |
|---|---|---|---|---|
| UV-5R Mini, `NRFB` | V0.05 | V1.7 | **N45** and earlier | The test radio for this project |
| UV-5R Mini, `5MINI NRFB` | V0.05 | V1.7 | N39 | [#4](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/4) |
| UV-5R Mini, `5RMINI NRFB` | V0.05 (written as "V5.05") | V1.7 | N39 | [#2](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/2) |
| Mini 5 | V0.05 | V1.7 | N39 | [#5](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/5) |
| UV-5R Mini, `NRFB` | V0.05 | V1.7 | N39 | [#8](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/8) |
| UV-5R Mini, two radios | not given | not given | N39 | [#1](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/1) |

One radio (`5RMINI NRFB`, V0.05, V1.7) failed with `RESULT 0x88` on N39 and was recovered
([#6](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/6)). If N45 works on yours, please open an issue with these details so it can be added.

## What you need

- A UV-5R Mini that passed the checks above.
- The Baofeng programming cable (USB, CH340), pushed **all the way** into the radio's jack.
- A **fully charged** battery. The update takes about 4 minutes and the radio must not lose power. After the first
  install, the battery gauge at the top right shows the charge.
- A Windows, Linux or macOS computer with [Python 3](https://www.python.org/) and pyserial:
  `py -m pip install pyserial`. See [Linux and macOS](#linux-and-macos).

Find the cable's COM port in Device Manager → Ports. The examples use `COM3`. Run every command from this folder.

### Linux and macOS

Every command works the same, with three changes. (These steps come from the UV-5RM version of this project, where they
were tested on Ubuntu 24.04 and reported working on macOS.)

- **Python:** type `python3` instead of `py`. Install the serial library with `sudo apt install python3-serial` on
  Ubuntu or Debian, or `python3 -m pip install pyserial` elsewhere.
- **Port:** use the cable's device instead of `COM3`: usually `/dev/ttyUSB0` on Linux, or `/dev/cu.usbserial-…` on
  macOS. `python3 -m serial.tools.list_ports` lists them. On Linux, if you get "permission denied", add yourself to the
  `dialout` group (`sudo usermod -aG dialout $USER`), then log out and back in.
- **Paths:** use `/` instead of `\`, for example `tools/mini_fw_update.py`.

## First install (from the factory firmware)

1. **Back up the radio (recommended).** This only reads: it saves your channels and the radio's calibration area.
   ```
   py tools\mini_read.py COM3 scan backup
   ```
2. **Put the radio in update mode.** Switch it off, hold **PTT-A** and the **`=`** side key, and switch it on. The
   screen shows the update screen.
3. **Flash.** The last argument is the image's SHA-256 (also in `firmware\SHA256SUMS.txt`). The tool refuses to send
   a file that doesn't match it.
   ```
   py tools\mini_fw_update.py COM3 flash firmware\mini-native-n45.ufw c24e9bf5dde808b7ddb27acab115605c1b29d9047b0bff31f2b94ee7217bb661
   ```
   You should see `image ok`, a `PONG`, then read counts scrolling for 3½–4 minutes, then
   `RESULT 0x00 in loader: OK`. **Don't touch the radio or the cable** until it says `Done`. The screen may go dark
   while it writes; that is normal.
4. The radio restarts by itself: the Blue Angel logo and chime, then the main screen.

## Updating to a newer build

No key combination is needed: the custom firmware listens for updates all the time.

1. Leave the radio on its main screen, with no app open and not transmitting. Check it answers:
   ```
   py tools\mini_native_diag.py COM3
   ```
   It should show `"build": ...`, `"rf_chip": "0x4829"` and `"tx_keyed": false`. Only flash when `tx_keyed` is false.
2. Flash the new image the same way as step 3 above. Your settings, channels and TEXT messages are kept.

The current build is **N45**. `SETTINGS` → `SYSTEM` → `VERSION` shows the build on the radio.

## Programming channels

Open `UV_Channels.html` in Chrome or Edge, connect the cable, and use **Read from radio** / **Write to radio**. It
can also load the built-in Clark County (Nevada) list as a starting point; change it to suit your area. It needs Chrome
or Edge on any system, because it reaches the cable through the browser.

### Channel CSV format

The page opens and saves CHIRP-style CSV files. It uses CHIRP's columns, plus two of its own for the bands (`MODE`):

- **`Bands`:** the names of the bands a channel is in, separated by `|`, for example `Ham|Weather`.
- **`BandList`:** only in the first row: every band in order, as `NAME=SHORT` separated by `|`. The short name (up to 5
  letters) is what the radio's main screen shows. There can be up to 16.

A plain CHIRP export has no `Bands` column, so its channels are put in the built-in Clark County bands by channel
number, which is wrong for any other list. Add a `Bands` column, or set the bands in the page after opening the file.

## Using the radio

| Key | Main screen |
|---|---|
| `0`–`9` | Type a frequency (VFO: 6 digits, MHz) or a channel number (3 digits) |
| `UP` / `DOWN` | Step the frequency, or the next/previous channel |
| `V/M` | Switch between VFO and channels |
| `A/B` | Switch between the two sides (locked when `VIEW` is `SINGLE`) |
| `[-]` | Pick a band (MODE); programmable |
| `MENU` | Apps and settings |
| `*` | Squelch level; hold = monitor (hold also unlocks the keys) |
| `#` | VFO: cycle the receive tone; **hold = scan** |
| Side `=` | HIGH/LOW power; hold = flashlight (both programmable) |
| PTT-B | Talk: hold it, wait a beat, then speak (the radio starts after 0.2 seconds) |
| PTT-A | Opens TEXT (programmable) |

In the settings lists: `MENU` edits an item, `UP`/`DOWN` change it, `MENU` keeps the change, `EXIT` puts the old value
back.

| Settings group | Items |
|---|---|
| CURRENT CHANNEL | W/N, PWR, RX TONE, TX TONE, SHIFT, OFFSET, BUSY LOCK, SCAN ADD, SAVE AS CH (VFO → a named channel), DELETE CH |
| ALL CHANNELS | SQL, MIC GAIN (`STD` = 55, `CAL` = factory value), STEP, TOT, TX INHIB, SCAN MD (time / carrier / stop), CH DISP (frequency / name / both) |
| AUDIO | BEEP, ROGER (roger / coin / Morse K / chirp), STE (squelch tail), RPT TAIL |
| DISPLAY | VIEW (`DUAL` = both sides, `SINGLE` = only the active one, large), LIGHT (screen time-out), AUTO LOCK |
| KEYS | Side key click and hold, PTT-A, `[-]` click and hold |
| SYSTEM | DEVICE ID (name at the end of TEXT messages), TX LOCK (band presets), BOOT SCR, BOOT SND, BATTERY, FREQ ERR, RF CHIP, VERSION, RESET |

### Device ID

`SETTINGS` → `SYSTEM` → `DEVICE ID` is a name of up to 10 letters that TEXT adds to every message you send, quick
messages and pings included: `ON MY WAY -KYLE`.

- `MENU` starts editing. Type with the number keys as in TEXT; pause a second to use the same key again.
- `EXIT` deletes a letter. With nothing left, it leaves without saving.
- `MENU` saves. An empty name turns it off (`OFF`).

A message is 50 characters including the name, so a name leaves a little less room. `RESET` keeps it.

## Back to the factory firmware

You need Baofeng's V0.05 file for `NRFB` radios. It is theirs, so it isn't here;
[issue 8](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/8) says which file it is. The radio refuses
that file as it is, so first repack it, then flash the result with the SHA-256 the first command prints:
```
py tools\make_back_to_stock.py firmware\mini-native-n45.ufw stock-nrfb-v0.05.ufw back-to-stock.ufw
py tools\mini_fw_update.py COM3 flash back-to-stock.ufw <the SHA-256 it printed>
```
lllSANTOSlll worked this out and used it to go from N39 to V0.05, and a second user confirmed it. Don't use it on a radio
that failed with `RESULT 0x88`: the factory file has the check that such a radio fails.

## Troubleshooting

| Problem | Fix |
|---|---|
| The tools get no answer | Push the cable fully in, charge the battery, unplug and replug the USB, then try again |
| TEXT messages often don't show DELIVERED | Check the battery gauge first: a nearly flat battery stops the radio from hearing the reply. Builds before N38 also missed many replies right after sending |
| `image sha256 ... does not match` | Wrong file or hash. Nothing was sent |
| The cable stops answering after transmitting | Transmitting with the cable plugged in can lock up the cable's USB chip. Unplug and replug it. Test transmit with the cable unplugged |
| The flash stopped part way | Run the same flash command again; the radio's loader waits for it. It then continues at a slower, safer speed and takes about 10 minutes |
| `RESULT 0x88` and a dark screen | The radio is waiting for another try. Leave the cable in, switch it off and on with no keys held, and flash this build (N45 or newer; N39 and older can't pass) with `--loader-baud 9600` at the end of the command. Please report how it went in [#6](https://github.com/jakegarrett13-afk/UV-5R_MINI_RADIO_MOD/issues/6) |
| Others say your voice is too loud or distorted | Lower `MIC GAIN` under `SETTINGS` → `ALL CHANNELS`, or choose `CAL`, the factory value |
| `SAVE OFF` on the main screen after starting | The memory area the firmware saves settings in already held other data, so it won't write there. The radio works, but settings changes aren't kept after switching off. Please report it |

## Building from source

The image is built from `fw/native` with JieLi's AC695N soundbox SDK 3.1.0 and their pi32v2 toolchain 2.4.6 (both
published by JieLi). `tools/cfg_minitest.py` and `tools/cfg_native.py` patch the SDK, `tools/build_sdk_ref.sh` builds
the ELF, and `tools/make_app_ufw.py` packages it. Packaging needs a base image made from the stock V0.04 firmware,
which isn't included here.

## Credits and licence

- The apps, protocols and UI are ported from the UV-5RM custom firmware, built on
  [bf-5rh-firmware-open](https://github.com/sophiel-meow/bf-5rh-firmware-open).
- The update protocol follows Codeplug Studio's UV-5R Mini updater, as used by the
  [MM9PDY firmware](https://github.com/pskillen/mm9pdy-firmware) project.
- Airband receive is based on a patch by lllSANTOSlll, who also worked out the way back to the factory firmware.
- [Open-UV5R-Mini](https://github.com/MegaTheLEGEND/Open-UV5R-Mini) and its users published findings about this radio that
  helped with the airband audio, the battery scale and `RESULT 0x88`.
- Licensed under the GNU GPL v3 (see `LICENSE`). Free to use, share and change; no warranty.
- The firmware image contains Baofeng's bootloader and stock resources, which are not covered by this licence.
