# OrbitPanel for OpenDeck on Linux

This project is unofficial and independent. It is neither endorsed nor supported by Roberts Space Industries or Cloud Imperium Games.

This free, non-commercial port of [CIG's reference plugin](https://github.com/cig-oss/sc-stardeck-plugin/tree/8e7c47f9f8834e31eb4363d9aff0d7fbd1ffc78b) is for Star Citizen only. It shows your local game telemetry and sends game actions you initiate. Read the included licence and notices in io.local.orbitpanel/notices before installing. Use the repository issue tracker for general support and contact the maintainers privately about sensitive data. Never include your passphrase or profile XML.

> **32-key XL** — For automatic page changes, install both release packages and select OrbitPanel-XL-Auto. See [install.md](https://github.com/Wild-Knight-Squadron/OrbitPanel/blob/main/install.md). Other models use manual profile selection in OpenDeck.

## Requirements and data use

Use the native Linux edition of OpenDeck. The port targets the [2.14.3 source tree](https://github.com/nekename/OpenDeck/tree/285ff45ca8ef6c29e9b03c5cb471232b5ac6db98). The prebuilt static executable is for x86-64. Python 3 runs the installer. Wine or Proton can run the game, provided it shares the host loopback interface. Flatpak file permissions and Wine process detection may vary.

Telemetry and actions use the game's [local gRPC interface](https://developers.robertsspaceindustries.com/sc/sdk/5.0.0/telemetry/) on 127.0.0.1 port 2942. The plugin sends display data to OpenDeck and your local peripherals. It keeps no telemetry history. OpenDeck can persist rendered images, profile settings and logs. Manual passphrases are saved as plaintext in settings/io.local.orbitpanel.json under the OpenDeck config directory. The installer sets owner-only permissions. Prefer the game folder option to avoid saving a second copy. Keep Local Services Access set to Local Only. Regenerate an exposed passphrase in-game.

## Install

1. Start OpenDeck once with your hardware attached, create a default profile, then quit OpenDeck completely, including its system tray process.
2. Extract the archive. In the OrbitPanel folder, run the following as your normal user.

    python3 install.py --list
    python3 install.py

3. For optional preconfigured pages, run the installer again. Change the model and path to match your system. The game folder should contain Bin64 and USER. For example, with one MK.2 device use

    python3 install.py --model mk2 --game-dir "/path/to/StarCitizen/LIVE"

   With multiple devices add `--device ID` using an ID from the list. You can supply the game folder separately without choosing a model. For a different config directory pass `--config PATH` to each command. The default is `$XDG_CONFIG_HOME/opendeck` or `~/.config/opendeck`. No existing layouts are overwritten. The installer keeps an existing binary.
4. Restart OpenDeck. Choose the OrbitPanel profile ending in -0, or drag actions from the OrbitPanel category onto your own keys. Try Global Plugin Settings → Demo mode → Fake data on any action. Return to Off for live data.
5. In Star Citizen, open Options → Comms, FOIP, VR & Head Tracking. Enable Game Telemetry. Enable Game Telemetry Actions for button commands and Game Telemetry Debug Info for FPS. If you omitted the game folder, uncheck automatic passphrase reading in the plugin's global settings and enter the passphrase shown in-game. No RSI account password is needed.

## Controls and profiles

The 15 keypad actions cover triggers, state toggles, gauges, warnings, boost, flight instruments, ship status, navigation, pilot, mission, master mode, operator mode, quantum drive, page navigation and game status. The seven encoder actions cover flight, ship, game, pilot, mission, navigation and master mode. Turn to change tabs, push to change style and tap the strip on supported hardware. Telemetry changes alone do not issue game commands. Destructive commands retain hold confirmation. Only commands permitted by the running game can be triggered through telemetry.

Use `mini`, `mk2` (also original 15-key), `xl`, `neo`, `plus` or `plus-xl`. The `mobile`, `virtual` and `galleon` templates require a compatible OpenDeck device provider reporting the matching dimensions and device type. They do not add hardware drivers. The file layouts/index.json maps each name to its page. Each page is a separate profile. Keep its filename intact for the XL Auto upgrade. XL social submenus use separate profiles too. Select Auto manually on the XL. It cannot take over another active profile. Disable automatic profile switching in global settings to stay on a custom layout.

Keyboard shortcuts require an optional working ydotool installation with ydotoold accessible to your user. They go to the focused window. Game actions via telemetry do not need it. No Elgato desktop software, marketplace installer or Elgato AI assistant is involved. Symbols and manufacturer abbreviations replace the original artwork. Several icon choices share a symbol.

## Troubleshooting and removal

If the category is missing, verify that plugins/io.local.orbitpanel/manifest.json is directly inside the OpenDeck configuration tree and orbitpanel is executable. OFFLINE usually indicates the service is unreachable. Check the correct LIVE or PTU channel and verify the listener with `ss -ltn | grep 2942`. STALE means the last values are being held. DEBUG OFF means the game is withholding debug statistics. If commands fail, check the game's action permission and the current seat or mode.

Quit OpenDeck and move plugins/io.local.orbitpanel outside the config tree before upgrading or uninstalling. To remove saved data, also delete settings/io.local.orbitpanel.json and the OrbitPanel-* profiles and corresponding cached image directories under each device after backing up customizations. Remove any remaining OrbitPanel keys in custom profiles. Do not share backups containing secrets.

## Verification and changes

Adapted the Rust runtime for Linux, added OpenDeck profile switching and menu navigation, Linux game-root lookup and ydotool chords, and converted the manifest, property inspector and layouts. The included symbols are independent replacements. The bundled SDK crates come from the pinned source. The linked RSI documentation currently displays 5.0.4 at the 5.0.0 URL.

Verified with Rust unit tests, selected mock-game integration tests, and a local WebSocket host simulating two OpenDeck devices. A live game, physical deck, real OpenDeck GUI, Wine/Proton launch detection and actual keyboard injection were not tested here.
