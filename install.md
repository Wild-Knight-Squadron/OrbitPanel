# Install OrbitPanel 1.0.2 on Linux

[Release downloads](https://github.com/Wild-Knight-Squadron/OrbitPanel/releases/tag/v1.0.2) · [Full guide and FAQ](https://github.com/Wild-Knight-Squadron/OrbitPanel/blob/v1.0.2/README.md) · [OpenDeck](https://github.com/nekename/OpenDeck)

This project is unofficial and independent. It is neither endorsed nor supported by Roberts Space Industries or Cloud Imperium Games.

## 1. Pick the right downloads

Use the **Assets** section of the GitHub release. The prebuilt plugin requires x86-64 Linux. You also need Python 3, a working OpenDeck installation and a Star Citizen build that supports telemetry. You can test the displays without the game. The plugin runs natively alongside a game running under Wine or Proton.

| Setup | Files | Steps |
|---|---|---|
| New 32-key Stream Deck XL installation | `OrbitPanel-linux-x86_64.tar.gz` and `OrbitPanel-XL-Fix-1.0.2.tar.gz` | Complete all steps |
| XL with all 13 OrbitPanel templates installed | `OrbitPanel-XL-Fix-1.0.2.tar.gz` | Quit OpenDeck and skip to [Step 4](#4-enable-xl-auto) |
| Stream Deck + XL, +, MK.2, Mini, Neo or Original | `OrbitPanel-linux-x86_64.tar.gz` | Skip Step 4 |
| Place individual keys on an existing profile | `OrbitPanel-linux-x86_64.tar.gz` | Choose plugin only in Step 3 and skip Step 4 |

The **XL Auto** upgrade supports the 32-key XL only. The **+ XL** is a separate model with encoders. GitHub’s source archives are for building the project.

For an optional integrity check, download `SHA256SUMS` into the same directory as the archives. Each downloaded archive should report `OK`.

```bash
cd ~/Downloads
sha256sum --check --ignore-missing SHA256SUMS
```

Before installing, review the licence and third-party notices in the archives. OrbitPanel processes telemetry locally for displays and sends actions when you operate a control. OpenDeck can save settings, logs and rendered images. A manually entered passphrase is stored in plaintext in the plugin settings. Prefer automatic lookup when possible.

## 2. Prepare OpenDeck

Connect the deck, launch OpenDeck and confirm the device responds. Create a profile if necessary. **Quit OpenDeck completely, including the system tray process**, before running either installer. Use the Linux account that runs OpenDeck. Do not use sudo.

```bash
cd ~/Downloads
tar -xzf OrbitPanel-linux-x86_64.tar.gz
cd OrbitPanel
python3 install.py --list
```

The list shows the config directory and known device IDs. If there are multiple IDs, add `--device "YOUR_DEVICE_ID"` to both the model installation and the XL upgrade. Old device directories also count. If you use a custom config path, supply `--config "/path/to/opendeck"` to every command, including `--list`. This directory should contain `profiles` and `plugins`.

## 3. Install the base plugin

From the extracted `OrbitPanel` directory, choose **one** option.

### Install templates and read the passphrase from the game

Replace the example channel path and model. Keep the quotation marks. Use the Linux directory that contains `Bin64`, usually alongside `USER`. Do not select the executable, the Wine prefix root or the `Bin64` directory itself.

```bash
python3 install.py --model xl --game-dir "/games/star-citizen/drive_c/Program Files/Roberts Space Industries/StarCitizen/LIVE"
```

The supported physical deck model names are `xl`, `plus-xl`, `plus`, `mk2` (also Original), `mini` and `neo`. The `mobile`, `virtual` and `galleon` templates require a compatible device provider.

### Install templates and enter the passphrase later

```bash
python3 install.py --model xl
```

### Install the plugin only

```bash
python3 install.py
```

The base installer keeps existing binaries and layouts. Running it again adds missing templates or changes the game path. To replace an older base binary on a non-XL device, quit OpenDeck, back up the plugin directory outside the plugins folder, move the original there, and reinstall with the desired game path. Keep the settings and profiles in place.

## 4. Enable XL Auto

Keep OpenDeck closed. Even if the base installer suggests selecting Flight, complete this step first.

```bash
cd ~/Downloads
tar -xzf OrbitPanel-XL-Fix-1.0.2.tar.gz
cd OrbitPanel-XL-Fix
python3 upgrade.py
```

Save the backup path printed by the upgrade. It preserves your original nine numbered pages and four social submenus, then creates **OrbitPanel-XL-Auto** as a fourteenth profile.

1. Start OpenDeck. Select your XL in the top-right device dropdown.
2. In the adjacent profile dropdown, select **OrbitPanel-XL-Auto**. All 32 slots are already configured.
3. Leave the dropdown on Auto. Press **SOCIAL → HAPPY → BACK → PILOT**. The keys should change while the dropdown stays fixed.
4. Select an existing slot and open **Global Plugin Settings**. Enable **Auto switch**, check the XL under **Decks**, and set **Keep the page** to **Until the situation changes**.

Do not replace the Auto slots. To customize a key, edit its numbered or social template in OpenDeck, quit OpenDeck and rerun `python3 ~/Downloads/OrbitPanel-XL-Fix/upgrade.py`. Select Auto again. Only OrbitPanel actions carry over.

## 5. Connect the game

If you skipped Step 4, reopen OpenDeck. Select a numbered layout ending in `-0` or drag an OrbitPanel action onto a custom profile. Use the profile dropdown to change static layouts manually.

In Star Citizen, go to **Options → Comms, FOIP, VR & Head Tracking**.

| Option | Value |
|---|---|
| Local Services Access | Local Only |
| Game Telemetry | Yes |
| Game Telemetry Actions | Yes for controls, off for telemetry-only use |
| Game Telemetry Debug Info | Optional, needed for FPS |

Open an OrbitPanel key’s **Global Plugin Settings**. Leave automatic lookup enabled if you supplied the channel directory. Otherwise, disable lookup and enter the **Game Telemetry Passphrase** from the game. Never enter your RSI password. OrbitPanel connects to `127.0.0.1:2942`. Keep access local because telemetry is unencrypted.

Set **Demo mode** to **Off**. Restart OpenDeck after changing action permissions. Enter the Persistent Universe and check a live gauge. On XL Auto, walk on foot, enter a pilot seat and exit. Expect **SELF → PILOT → SELF**, allowing a short delay between transitions.

## Troubleshooting

| Symptom | Check |
|---|---|
| No device IDs | OpenDeck must have saved a profile for the device. Check the config path, especially with Flatpak. |
| No Auto option | Confirm all 13 XL templates exist for this device, run Step 4 and restart OpenDeck. |
| PILOT lights up but keys stay the same | Select **OrbitPanel-XL-Auto** in the profile dropdown. A navigation button by itself cannot change a regular OpenDeck profile. |
| Fake data works but seat changes do nothing | Turn off demo mode, check live telemetry and toggle auto switching off and on to release a manual hold. |
| OFFLINE | Check the channel, passphrase and local listener with `ss -ltn 'sport = :2942'`. A listener alone does not confirm authentication. |
| All 193 commands are missing | Enable Game Telemetry Actions, enter the game, then restart OpenDeck to request a fresh action list. |
| Only two FOIP commands are missing | Those commands are unavailable. The warning does not prevent navigation or other supported commands. |

## Undo the XL upgrade

Select an original layout, quit OpenDeck and run the following with the exact backup path saved in Step 4. Repeat any device or config options used during installation.

```bash
python3 ~/Downloads/OrbitPanel-XL-Fix/upgrade.py --restore "/path/to/printed/backup"
```

The backup restores the shared plugin files and the selected device’s previous Auto profile, if one existed. The first backup normally removes Auto. For full removal, see [Rollback and removal](https://github.com/Wild-Knight-Squadron/OrbitPanel/blob/v1.0.2/README.md#rollback-and-removal).
