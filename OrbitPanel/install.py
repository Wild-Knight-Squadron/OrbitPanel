#!/usr/bin/env python3
"""Install OrbitPanel in a per-user OpenDeck configuration."""
import argparse, json, os, shutil, sys, tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
ID='io.local.orbitpanel'
index=json.loads((HERE/'layouts/index.json').read_text())
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--config',type=Path,default=Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'.config')/'opendeck')
parser.add_argument('--device',help='OpenDeck device ID')
parser.add_argument('--model',choices=list(index))
parser.add_argument('--game-dir',type=Path,help='Absolute path to the game channel, e.g. LIVE')
parser.add_argument('--list',action='store_true',help='List device IDs and exit')
args=parser.parse_args()
config=args.config.expanduser().resolve()
profiles=config/'profiles'
devices=sorted(d.name for d in profiles.glob('*') if d.is_dir() and not d.is_symlink())
if args.list:
    print('Config directory',config)
    print('Device IDs',devices or 'None found. Open OpenDeck with your device connected and create a profile.')
    sys.exit()
if args.device and args.device not in devices:parser.error('Unknown device. Run with --list first.')
if args.model and not args.device:
    if len(devices)!=1:parser.error('Choose a device with --device. Run --list to see IDs.')
    args.device=devices[0]
if args.device and not args.model:parser.error('Choose --model for the device.')
if args.game_dir and not (args.game_dir/'Bin64').is_dir():parser.error('Expected a channel folder containing Bin64.')
if not config.is_dir():parser.error('Open OpenDeck once or supply --config PATH.')
os.umask(0o077)
plugin=config/'plugins'/ID
plugin.parent.mkdir(exist_ok=True)
if not plugin.exists():
    with tempfile.TemporaryDirectory(dir=config) as tmp:
        stage=Path(tmp)/ID
        shutil.copytree(HERE/ID,stage)
        (stage/'orbitpanel').chmod(0o755)
        stage.rename(plugin)
    print('Installed',plugin)
elif not (plugin/'orbitpanel').is_file() or plugin.is_symlink():
    parser.error('Existing plugin path is occupied. Move it aside first.')
else:print('Keeping existing plugin binary and settings.')
if args.game_dir:
    link=plugin/'game-root'
    if link.is_symlink():link.unlink()
    link.write_text(str(args.game_dir.resolve()))
settings=config/'settings'/(ID+'.json')
settings.parent.mkdir(exist_ok=True)
if not settings.exists():
    with settings.open('x') as f:json.dump({},f)
if settings.is_file() and not settings.is_symlink():settings.chmod(0o600)
if args.model:
    for name,title in sorted(index[args.model].items()):
        target=profiles/args.device/(name+'.json')
        try:
            with target.open('xb') as f:f.write((HERE/'layouts'/args.model/target.name).read_bytes())
            print('Added',name,title)
        except FileExistsError:print('Kept',name)
    print('Select the profile ending in -0 for Flight.')
else:print('Drag OrbitPanel actions onto keys, or run again with --model to add profiles.')
