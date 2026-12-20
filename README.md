# OrbitPanel for OpenDeck on Linux

OrbitPanel puts Star Citizen telemetry and controls on your Stream Deck. Watch shields, fuel, speed and warnings, or press a key to request landing clearance, toggle lights or open mobiGlas. The plugin runs natively on Linux and connects to the game on the same computer.

This project is unofficial and independent. It is neither endorsed nor supported by Roberts Space Industries or Cloud Imperium Games.

> [!IMPORTANT]
> **Stream Deck XL owners need two archives for automatic switching.** Install the base plugin and its 13 XL layouts, run the XL Auto upgrade, then select **OrbitPanel-XL-Auto** in OpenDeck. Leave that profile selected while playing. The buttons change in place. You do not need to add a Profile Navigation button.

[Choose a setup](#choose-a-setup) · [Install](#installation) · [Connect the game](#connect-star-citizen) · [Test](#verify-your-setup) · [Customize](#customize-the-xl) · [FAQ](#faq-and-troubleshooting) · [Rollback](#rollback-and-removal) · [Build](#build-from-source)

## Download OrbitPanel 1.0.2

[Download the Linux release](https://github.com/Wild-Knight-Squadron/OrbitPanel/releases/tag/v1.0.2) · [Follow the installation guide](install.md)

## Start from this repository

This checkout includes the XL Auto 1.0.2 changes. To build locally, follow [Build from source](#build-from-source). For prebuilt packages, choose the release assets listed below.

## Choose a setup

| What you want | Files to download | Where to start |
|---|---|---|
| A 32-key Stream Deck XL that follows your seat and activity | `OrbitPanel-linux-x86_64.tar.gz` and `OrbitPanel-XL-Fix-1.0.2.tar.gz` | [Install both packages](#installation) |
| XL with the 13 base layouts already installed | `OrbitPanel-XL-Fix-1.0.2.tar.gz` | [Add XL Auto](#3-add-xl-auto) |
| Individual actions on an existing OpenDeck profile | `OrbitPanel-linux-x86_64.tar.gz` | [Install the plugin only](#2-install-the-base-plugin) |
| Preconfigured layouts on another model | `OrbitPanel-linux-x86_64.tar.gz` | [Choose your model](#models-and-compatibility) |
| A local build or code review | `OrbitPanel-source.tar.gz` (includes XL Auto source) | [Build from source](#build-from-source) |

Use the named release archives. GitHub’s automatically generated source downloads may omit the compiled executable. Keep the extracted installer folders for later changes.

### Models and compatibility

| Hardware | Installer model | Available setup |
|---|---|---|
| Stream Deck XL, 32 keys | `xl` | Base layouts and XL Auto 1.0.2 |
| Stream Deck Original or MK.2, 15 keys | `mk2` | Base layouts |
| Stream Deck Mini | `mini` | Base layouts |
| Stream Deck Neo | `neo` | Base layouts |
| Stream Deck + | `plus` | Base layouts with encoders |
| Stream Deck + XL | `plus-xl` | Base layouts with encoders |
| Mobile, Virtual, Galleon | `mobile`, `virtual`, `galleon` | Templates only. A compatible device provider must report the expected device type and dimensions. |

**XL and + XL are different devices.** The 1.0.2 upgrade is for the 32-key XL only. On other models, select layouts manually from OpenDeck’s profile dropdown.

The port targets [OpenDeck 2.14.3](https://github.com/nekename/OpenDeck/tree/285ff45ca8ef6c29e9b03c5cb471232b5ac6db98). That version [restricts profile changes requested by plugins](https://github.com/nekename/OpenDeck/blob/285ff45ca8ef6c29e9b03c5cb471232b5ac6db98/src-tauri/src/events/inbound/mod.rs#L114-L119). XL Auto works within one profile, so OpenDeck can keep its normal permissions.

### Requirements

- Linux on x86-64 for the prebuilt executable, Python 3 for installation and a working [OpenDeck installation](https://github.com/nekename/OpenDeck). The native Linux package is the simplest setup.
- A device that OpenDeck already recognizes. Confirm a normal OpenDeck key works before installing OrbitPanel.
- A Star Citizen build with [Game Telemetry](https://developers.robertsspaceindustries.com/sc/sdk/5.0.0/telemetry/). Wine or Proton can run the game if it shares the host’s loopback network.
- Optional `ydotool` and a working `ydotoold` for keyboard shortcuts. Direct telemetry commands work independently of these tools.

The prebuilt plugin runs without Rust, Node.js or the Elgato desktop app. Read the [privacy notes](#privacy-and-security) before entering a passphrase.

## Installation

The examples assume Bash and downloads in `~/Downloads`. Run the installers as the same Linux user who runs OpenDeck. **Do not use sudo.**

### 1. Prepare OpenDeck

1. Connect your Stream Deck and start OpenDeck.
2. Select the device in the upper-right corner. Create a profile if the device has none.
3. Quit OpenDeck completely, including its system tray process. This prevents it from saving an older copy of a profile over your changes.
4. Extract the base archive and list the device directories.

```bash
cd ~/Downloads
tar -xzf OrbitPanel-linux-x86_64.tar.gz
cd OrbitPanel
python3 install.py --list
```

The command prints the configuration directory and known device IDs. With one device directory, the installer can select it automatically. With multiple directories, including old devices, use [explicit device selection](#multiple-devices-and-custom-config-directories).

### 2. Install the base plugin

Choose **one** of the following commands from `~/Downloads/OrbitPanel`.

**Stream Deck XL with automatic passphrase lookup** — replace the example path with your actual Linux path. Keep the quotes around paths with spaces.

```bash
python3 install.py --model xl --game-dir "/games/star-citizen/drive_c/Program Files/Roberts Space Industries/StarCitizen/LIVE"
```

**Stream Deck XL with manual passphrase entry** — you can add the game directory later.

```bash
python3 install.py --model xl
```

**Another model** — substitute the correct model from the table above.

```bash
python3 install.py --model mk2
```

**Plugin only** — use this if you want to drag actions onto your own profile.

```bash
python3 install.py
```

The installer creates `plugins/io.local.orbitpanel` under your OpenDeck configuration directory. With a model selected, it adds missing layouts and keeps existing files. Rerunning it preserves the installed binary and existing keys.

For XL, expect nine numbered profiles and four social submenus. If the installer suggests selecting the profile ending in `-0`, that is the base Flight layout. **Continue to Step 3 for automatic switching.** Other users can restart OpenDeck, select a supplied profile or add actions, and [connect the game](#connect-star-citizen).

### 3. Add XL Auto

Keep OpenDeck closed. The upgrade reads all 13 XL profiles and builds a fourteenth profile containing the bindings for each of the 32 keys.

```bash
cd ~/Downloads
tar -xzf OrbitPanel-XL-Fix-1.0.2.tar.gz
cd OrbitPanel-XL-Fix
python3 upgrade.py
```

The upgrade prints a backup directory and the selected device ID. Save the backup path for [rollback](#rollback-and-removal). Your game directory and global settings carry over.

### 4. Activate XL Auto

1. Restart OpenDeck and select your **Stream Deck XL** in the upper-right device dropdown.
2. In the adjacent **profile dropdown**, select **OrbitPanel-XL-Auto**. It should already contain 32 slots.
3. Select an existing slot to open its settings. Under **Global Plugin Settings**, set **Demo mode** to **Off** and **Auto switch** to **On**. Check that your device is enabled under **Decks**.
4. For your first test, set **Keep the page** to **Until the situation changes**. If you changed the seat mappings, use **Reset auto switch to defaults** to restore them.

> [!TIP]
> Leave the dropdown on **OrbitPanel-XL-Auto**. Selecting a numbered profile takes you into a static layout. Replacing an Auto slot with a regular action removes that key’s page bindings.

### Multiple devices and custom config directories

Run `--list` first and replace `sd-EXAMPLE` with the exact ID. Use the same directory and device for both scripts.

```bash
CFG="${XDG_CONFIG_HOME:-$HOME/.config}/opendeck"
python3 ~/Downloads/OrbitPanel/install.py --config "$CFG" --list

DEVICE="sd-EXAMPLE"
python3 ~/Downloads/OrbitPanel/install.py --config "$CFG" --device "$DEVICE" --model xl
python3 ~/Downloads/OrbitPanel-XL-Fix/upgrade.py --config "$CFG" --device "$DEVICE"
```

Change `CFG` if OpenDeck uses another location. It must point to the directory containing `plugins` and `profiles`. The executable, global settings and game directory are shared across devices. Layouts belong to individual devices. Run the upgrade once for each XL you want to configure.

## Connect Star Citizen

In **Options → Comms, FOIP, VR & Head Tracking**, check these settings. Names may vary slightly by game build.

| Game setting | Recommended value | Purpose |
|---|---|---|
| Local Services Access | Local Only | Keeps the service on this computer |
| Game Telemetry | Yes | Enables live readings |
| Game Telemetry Actions | Yes for controls | Allows deliberate button presses to send supported commands |
| Game Telemetry Debug Info | Optional | Enables FPS and debug readings |

For a display-only setup, leave actions disabled and avoid assigning keyboard shortcuts. Keyboard shortcuts operate separately from telemetry permissions.

If you prefer [RSI’s configuration file method](https://developers.robertsspaceindustries.com/resources/streamdeck/options/), add the lines you need to the active channel’s `user.cfg`, such as `LIVE/user.cfg`. The second line enables controls and the third enables debug statistics.

```ini
server.game.telemetry.enabled = 1
server.game.telemetry.trigger.actions.enabled = 1
server.game.telemetry.debug.displayinfo = 1
```

### Passphrase options

- **Automatic lookup.** Point `--game-dir` at the channel directory containing `Bin64` and `USER`. Leave **Read from the game folder chosen during installation** enabled. OrbitPanel looks for the saved telemetry passphrase in the game’s default player profile. Start the game and enable telemetry first if the profile has not been created yet.
- **Manual entry.** Copy **Game Telemetry Passphrase** from the game’s Comms settings. In an OrbitPanel key’s global settings, turn off automatic lookup and paste it into **Passphrase**. Never enter your RSI account password.

To change channels, quit OpenDeck and update the path. This example switches to PTU.

```bash
python3 ~/Downloads/OrbitPanel/install.py --game-dir "/games/star-citizen/drive_c/Program Files/Roberts Space Industries/StarCitizen/PTU"
```

Restart OpenDeck after switching channels or changing action permissions. The plugin fetches the game’s supported action list when it connects.

## Verify your setup

Test one layer at a time so you can tell where a problem starts.

| Test | What to do | Expected result |
|---|---|---|
| Display without the game | Choose **Demo mode → Fake data** on an OrbitPanel key | Gauges display simulated readings. Return to **Off** before live testing. |
| Manual XL navigation | In XL Auto, press **SOCIAL → HAPPY → BACK → PILOT** | Emotes appear, then the social menu, then flight instruments. The profile dropdown stays fixed. |
| Live telemetry | Enter the Persistent Universe and watch a value such as speed or fuel | The key reflects live data when the corresponding telemetry is available. |
| Automatic XL navigation | Walk on foot, enter the pilot seat, then get out | After each configured delay, the layout follows **SELF → PILOT → SELF**. |
| Game command | On foot, use **Trigger Action** with `toggle_flashlight` | One press toggles the flashlight if the game allows that action. |

Demo data does not drive automatic seat changes. Test those in a live session. The plugin pauses automatic changes while offline, loading, in the front end or while the player is dead.

## Customize the XL

### Page map

The **Opens page** setting counts from 1. Filenames count from 0. For example, enter **5** to open the On Foot layout stored as `OrbitPanel-XL-4`.

| Opens page | Template profile | Layout | Default use |
|---:|---|---|---|
| 1 | `OrbitPanel-XL-0` | PILOT | Pilot seat |
| 2 | `OrbitPanel-XL-1` | SHIP | Crew seat |
| 3 | `OrbitPanel-XL-2` | WEP | Gunner seat |
| 4 | `OrbitPanel-XL-3` | IFCS | Manual flight controls page |
| 5 | `OrbitPanel-XL-4` | SELF | On foot and EVA |
| 6 | `OrbitPanel-XL-5` | SOCIAL | Manual emote and communication menu |
| 7 | `OrbitPanel-XL-6` | MINE | Mining mode |
| 8 | `OrbitPanel-XL-7` | SALV | Salvage mode |
| 9 | `OrbitPanel-XL-8` | SCAN | Scanning mode |

The SOCIAL page opens `OrbitPanel-XL-HAPPY`, `OrbitPanel-XL-HOSTILE`, `OrbitPanel-XL-MOOD` and `OrbitPanel-XL-SIGNAL` as submenus. **BACK** returns to SOCIAL. These submenus do not use numbered pages.

### Change a button

For example, to put a landing gear toggle on the flight page:

1. In OpenDeck, switch temporarily to **OrbitPanel-XL-0**.
2. Drag **OrbitPanel → State Toggle** onto the desired key and choose the landing gear field. Keep the navigation column intact if you want to use the supplied menu.
3. Quit OpenDeck completely so it saves your change.
4. Refresh the Auto profile.

```bash
python3 ~/Downloads/OrbitPanel-XL-Fix/upgrade.py
```

5. Restart OpenDeck, select **OrbitPanel-XL-Auto** and test the key in the pilot seat.

XL Auto copies OrbitPanel action bindings and their settings when you run the upgrade. It does not continuously read template changes. Empty positions, actions from other plugins and OpenDeck multi-actions become blank in Auto. Keep the original template names and all 32 positions per layout. Changes to global settings do not require rebuilding Auto.

### Profile Navigation buttons

Add these to the **templates** when customizing XL Auto. A navigation key placed on an unrelated profile can light up in response to telemetry even when OpenDeck rejects the profile change.

| Key behavior | What pressing it does |
|---|---|
| Page tab | Opens the numbered page. **Also lit on** adds highlights on other pages without changing the destination. |
| Home | Opens page 1. |
| Previous page / Next page | Moves one page and wraps at either end. |
| Page key | Tap for the next page. Hold for at least half a second to go home. |
| Current page | Displays the active page and returns home when pressed. |

Under **Keep the page**, choose whether a manually selected page stays until the situation changes, returns after a timer, or stays until you toggle automatic switching off and on. The last option can make seat changes appear to have stopped working.

## FAQ and troubleshooting

### I installed the plugin. Why is there no XL Auto profile?

The base installer creates 13 XL templates only when run with `--model xl`. The separate [XL upgrade](#3-add-xl-auto) creates Auto. OpenDeck must be closed during installation. Check the files under your config directory.

```bash
CFG="${XDG_CONFIG_HOME:-$HOME/.config}/opendeck"
find "$CFG/profiles" -type f -name 'OrbitPanel-XL-*.json' | sort
```

Expect 14 files for each upgraded XL. If any original templates are missing, rerun the base installer with `--model xl`, then rerun the upgrade. The base installer keeps existing templates.

### PILOT lights up when I sit down, but the rest of the keys stay the same. Why?

Check the **profile dropdown** first. A highlighted tab means the plugin is tracking a page. The 32 dynamic slots only work inside **OrbitPanel-XL-Auto**. Select it and try the manual SOCIAL test. If you replaced any slots, quit OpenDeck and rerun the upgrade.

### Manual navigation works, but automatic switching does not. What should I check?

1. Turn Demo mode off and confirm a live gauge changes.
2. Verify **Auto switch**, the device checkbox, seat mappings and **Keep the page** in global settings.
3. Toggle Auto switch off and on to release a manual hold.
4. Leave the seat and re-enter it, waiting a few seconds each time. The game must report a recognized seat or operator mode.
5. If the OpenDeck dropdown itself changes, check OpenDeck’s application-specific profile rules. Another rule may be taking you out of XL Auto.

The launch option cannot bring XL Auto back from an unrelated OpenDeck profile. Select it manually.

### OpenDeck shows no OrbitPanel category or the installer finds no device

Start OpenDeck with the device attached, create a profile, quit, then run `install.py --list`. Verify the configuration directory. These commands should show the manifest and an executable with execute permissions.

```bash
CFG="${XDG_CONFIG_HOME:-$HOME/.config}/opendeck"
PLUGIN="$CFG/plugins/io.local.orbitpanel"
ls -l "$PLUGIN/manifest.json" "$PLUGIN/orbitpanel"
uname -m
```

The prebuilt binary expects `x86_64`. For a sandboxed installation such as Flatpak, check the sandbox’s actual config directory and file access. Manual passphrase entry can help if the sandbox cannot read the Wine prefix.

### Where is my game directory under Wine or Proton?

Find the Linux folder containing `StarCitizen.exe`. If the executable is in `.../StarCitizen/LIVE/Bin64/StarCitizen.exe`, pass `.../StarCitizen/LIVE` to the installer. A Wine path beginning with `C:\` will not work as a Linux filesystem path. Quote paths containing spaces.

### What do OFFLINE, STALE and DEBUG OFF mean?

| Display | Meaning | First check |
|---|---|---|
| OFFLINE | No active telemetry session | Start the game, enable telemetry and check the passphrase. |
| STALE | No fresh frames for about five seconds | Wait through loading. Reconnect if the display stays frozen during play. |
| DEBUG OFF | Debug statistics are unavailable | Enable Game Telemetry Debug Info for FPS views. |
| Missing ship values | The current frame may lack vehicle data | Sit at the controls and check a ship-specific gauge again. |

Check whether the local service is listening while the game runs.

```bash
ss -ltn 'sport = :2942'
```

A listener confirms that a process opened the port. It does not verify authentication. If you regenerated your passphrase, update the saved value or confirm automatic lookup points to the correct channel.

### Why are 193 actions missing?

The base catalog has 193 entries. This warning means none of those names matched the live list received at connection time. It does not establish why. Confirm **Game Telemetry Actions** is enabled separately from telemetry, enter the game, then fully restart OpenDeck to refresh the list. If the warning persists, record the game build and whether gauges work.

### Only two FOIP actions are missing. Can I ignore that?

Yes, if you do not use `foip_pushtotalk` or `foip_pushtotalk_proximity`. A missing action affects keys bound to that command. It does not disable page navigation. Other listed actions can still depend on your current seat or game state.

### Why does a key show a value but do nothing when pressed?

Some keys are display-only until you configure a press action. Check the binding, the game’s action permission and the current seat. Some actions require a deliberate hold. Try a simple permitted command before troubleshooting a complex binding. Avoid using eject or self-destruct as test buttons.

### Do keyboard shortcuts work on Wayland?

OrbitPanel uses `ydotool` for configured shortcuts. Check that `ydotoold` is running and that your desktop user can access its socket. Shortcuts go to the focused window. Prefer direct telemetry commands where available. Do not run OpenDeck as root.

### Can I use my own profile names or mix in other plugins?

You can place ordinary OrbitPanel actions alongside other plugins in a regular OpenDeck profile. XL Auto uses the exact 13 template names above and only copies OrbitPanel bindings. The Profile Navigation action has no arbitrary OpenDeck profile picker.

## Rollback and removal

### Undo an XL upgrade

Select an original layout, quit OpenDeck and use the exact backup path printed by the upgrade. Replace the example below. Repeat the same `--config` and `--device` arguments if you used them during installation.

```bash
python3 ~/Downloads/OrbitPanel-XL-Fix/upgrade.py --restore "/path/to/printed/backup"
```

Backups are under `orbitpanel-backups` in the OpenDeck config directory. Each run backs up the previous plugin files and any previous Auto profile for the selected device. Restoring a later backup returns to that revision. Restoring the first upgrade removes Auto if it did not previously exist. The plugin binary is shared, so rollback also affects other attached devices.

### Remove OrbitPanel

1. Switch to a different profile, remove OrbitPanel actions from custom profiles and quit OpenDeck.
2. Back up your custom layouts. Move `plugins/io.local.orbitpanel` outside the OpenDeck config directory.
3. Remove only the unwanted `OrbitPanel-*` profiles under the appropriate device directory. Optional cleanup includes corresponding image caches, `settings/io.local.orbitpanel.json` and upgrade backups.
4. Restart OpenDeck. Disable game telemetry if you no longer use it.

## Privacy and security

OrbitPanel uses the local game telemetry service at `127.0.0.1:2942` and OpenDeck’s local WebSocket connection. It processes live data for display and sends player-initiated commands. Page changes alone do not issue game actions. The plugin keeps no telemetry history. OpenDeck can persist rendered images, settings and logs.

Keep **Local Services Access** on **Local Only**. The game’s telemetry connection is unencrypted. A manually entered passphrase is stored as plaintext in `settings/io.local.orbitpanel.json`. The installer restricts that file to the owner. Automatic lookup stores the game directory in the plugin’s `game-root` file and reads the game profile locally.

Never post a passphrase, player profile XML, raw settings file or unredacted backup. Regenerate an exposed passphrase in the game. For a private security or privacy concern, contact the distributor privately before posting technical details.

## Build from source

The source build requires Linux, Rust 1.95 or later, Cargo, a C compiler, Make, binutils, `protoc`, Node.js 20 or later and Python 3.11 or later. Cargo downloads the locked dependencies during the first build.

```bash
# From the repository root
bash build.sh
```

For a static x86-64 build on Linux, run the following instead.

```bash
rustup target add x86_64-unknown-linux-musl
bash build.sh --static
```

The first generation pass may report missing artwork. The script generates the artwork and requires the final generation pass to succeed. It places the executable in both installer directories. The XL patch is already applied.

Quit OpenDeck and install from the repository root. For a 32-key XL with one device directory, use the following commands.

```bash
python3 OrbitPanel/install.py --list
python3 OrbitPanel/install.py --model xl
python3 OrbitPanel-XL-Fix/upgrade.py
```

Use the device and channel options described above as needed. For other models, substitute the model name and omit the XL upgrade. Restart OpenDeck and follow [Activate XL Auto](#4-activate-xl-auto) or [Connect Star Citizen](#connect-star-citizen).

### Tests and validation

From the built source directory, run the Rust tests and the simulated OpenDeck smoke test.

```bash
(cd ref && CARGO_PROFILE_RELEASE_OPT_LEVEL=2 cargo test --release --locked -p sc-streamdeck --lib --tests)
python3 -m venv .venv
.venv/bin/python -m pip install 'websockets>=14,<17'
.venv/bin/python smoke.py
```

The XL fix includes a separate `source/auto_test.py` and instructions for a disposable configuration in its README. That test rejects native profile switching and exercises simulated seat changes, manual navigation and a deliberate game command. The base smoke test alone cannot establish that OpenDeck will accept a profile switch.

The XL update passed 840 Rust unit tests, with two manual image-export tests ignored. Its simulated host and game exercised eight automatic transitions and four manual transitions. Physical hardware, the OpenDeck GUI and live Wine or Proton sessions still need independent verification.

## Reporting an issue

Include your Linux distribution, OpenDeck version and installation method, device model, OrbitPanel version, game build and channel, and Wine or Proton version. Describe the selected profile, whether live gauges work, and the first failing step in [Verify your setup](#verify-your-setup). Redact credentials, serial numbers, personal paths and player information.

## Credits and licensing

OrbitPanel adapts [CIG’s StarDeck reference implementation](https://github.com/cig-oss/sc-stardeck-plugin/tree/8e7c47f9f8834e31eb4363d9aff0d7fbd1ffc78b) for [OpenDeck](https://github.com/nekename/OpenDeck). Changes include Linux game directory lookup, keyboard shortcut support, profile conversion, independent symbols and the XL Auto layout system. The Elgato-specific AI assistant is outside the scope of this port.

This is a free, non-commercial project for Star Citizen. The reference code is source-available under the [Star Citizen Developer Terms and Licence](https://github.com/cig-oss/sc-stardeck-plugin/blob/8e7c47f9f8834e31eb4363d9aff0d7fbd1ffc78b/LICENSE). Review the licence and notices in the plugin’s `notices/` directory or the source archive’s `ref/` directory before use or redistribution. Third-party components retain their own licences.
