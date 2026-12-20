# OrbitPanel XL Auto 1.0.2

This project is unofficial and independent. It is neither endorsed nor supported by Roberts Space Industries or Cloud Imperium Games. Free non-commercial Star Citizen use only. See notices/ for licences. Use the repository issue tracker for support and contact maintainers privately about sensitive data. Keep your credentials private.

This update requires the original OrbitPanel Linux x86-64 plugin and its 13 XL layouts. OpenDeck 2.14.3 restricts switchProfile to two built-in plugin IDs. This version uses ordinary key updates inside one profile. It does not change OpenDeck permissions or impersonate another plugin.

## Upgrade

1. Fully quit OpenDeck, including the tray process. Extract the archive and open a terminal in OrbitPanel-XL-Fix.
2. Run `python3 upgrade.py` as your normal account. If multiple devices have XL layouts, append `--device ID`. Use `--config PATH` for a nondefault OpenDeck config.
3. Keep the backup path printed by the installer. Restart OpenDeck and select **OrbitPanel-XL-Auto** for the XL. Leave it selected. The dropdown stays fixed. The buttons and bindings change. The old profiles serve as templates and can still be selected for editing.
4. In Global Plugin Settings set Demo mode to Off, Auto switch to On, and ensure the XL is enabled. Use the default manual behavior that returns to automatic when the situation changes. You can use Reset auto switch to defaults to clear custom switching rules. Only the live game drives automatic changes.

Try SOCIAL, HAPPY, BACK and PILOT manually. In the game, walk on foot, take the pilot seat, then get out. Expect SELF → PILOT → SELF after the configured delay. The mode also follows crew and gunner seats, mining, salvage and scanning, subject to settings. The game must report the seat and operator mode. Switching pauses during loading and loss of connection. This upgrade cannot take over a different active OpenDeck profile. In particular the launch setting cannot bring you back from another app's profile.

## Editing and rollback

Auto is a snapshot. Edit individual buttons on the original numbered or social profiles. Quit OpenDeck and rerun the upgrade to refresh Auto. The Auto slot inspector provides global settings. Keep all 32 Auto slots intact. Only OrbitPanel keys are included. Empty or other-plugin keys are blank. Keyboard shortcuts still require ydotool. The two unavailable FOIP actions do not affect navigation.

The upgrade replaces the plugin executable, manifest and two inspector files. It creates or refreshes only OrbitPanel-XL-Auto and backs up affected files under orbitpanel-backups in the OpenDeck config. It leaves the original templates, game folder pointer and global settings alone. All processing is local. Protect backups like other profile files. No game files are modified.

To undo, select an original profile and quit OpenDeck. Run `python3 upgrade.py --restore "/path/printed/during/upgrade"` with the same device and config arguments if used. Restart OpenDeck.

## Source and verification

The XL patch is included in this repository. From the repository root, run `bash build.sh` to build both installers.

The included integration test expects a disposable OpenDeck config with OrbitPanel and this update installed for device XL. With grpcio, grpcio-tools and websockets 16 installed, generate Python bindings with the following commands from the original source root. Replace FIX with the absolute directory of this upgrade and CONFIG with the temporary configuration path. Do not use your live configuration for tests.

    mkdir -p generated
    python3 -m grpc_tools.protoc -Iref/crates/sc-telemetry-proto/proto --python_out=generated --grpc_python_out=generated sc/game/telemetry/v1/{api,types}.proto
    PYTHONPATH=generated python3 "$FIX/source/auto_test.py" "$CONFIG"

The binary passed a local mock gRPC and WebSocket test with switchProfile prohibited. The test exercised eight automatic and four manual transitions, checked for image output and confirmed only the explicit flashlight press sent a game command. 840 Rust unit tests passed. Two image-export tests were ignored. No physical XL, running OpenDeck GUI or live game was available for testing.
