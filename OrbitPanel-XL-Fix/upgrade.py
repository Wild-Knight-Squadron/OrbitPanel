#!/usr/bin/env python3
"""Add an in-plugin XL panel to an existing OrbitPanel installation."""
import argparse, datetime, json, os, shutil, tempfile
from pathlib import Path

uid='io.local.orbitpanel'
here=Path(__file__).resolve().parent
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('--config',type=Path,default=Path(os.getenv('XDG_CONFIG_HOME') or Path.home()/'.config')/'opendeck')
cli.add_argument('--device')
cli.add_argument('--restore',type=Path,help='Backup directory printed during upgrade')
args=cli.parse_args()
os.umask(0o077)
root=args.config.expanduser().resolve()
plug=root/'plugins'/uid
files=['orbitpanel','manifest.json','propertyinspector/pi.html','propertyinspector/pi.js']
if not all((plug/f).is_file() for f in files):cli.error('Existing OrbitPanel plugin required.')
devs=[p for p in (root/'profiles').iterdir() if p.is_dir() and not p.is_symlink() and (p/'OrbitPanel-XL-0.json').exists()]
if args.device:devs=[p for p in devs if p.name==args.device]
if len(devs)!=1:cli.error('Select one XL with --device ID. Found '+str([p.name for p in devs]))
device=devs[0]
auto=device/'OrbitPanel-XL-Auto.json'
def atomic(dst,content,mode=0o600):
    with tempfile.NamedTemporaryFile(dir=dst.parent,delete=False) as f:
        f.write(content)
        os.fchmod(f.fileno(),mode)
    os.replace(f.name,dst)
def restore(b):
    if (b/'device').read_text()!=device.name:cli.error('This backup belongs to a different device.')
    for f in files:
        atomic(plug/f,(b/f).read_bytes(),0o755 if f=='orbitpanel' else 0o600)
    if (b/auto.name).exists():atomic(auto,(b/auto.name).read_bytes())
    elif auto.exists():auto.unlink()
if args.restore:
    restore(args.restore)
    print('Restored previous version.')
    raise SystemExit
manifest=json.loads((plug/'manifest.json').read_text())
slot=uid+'.xl-slot'
base='OrbitPanel-XL-'
pages={}
for suffix in [str(i) for i in range(9)]+['HAPPY','HOSTILE','MOOD','SIGNAL']:
    name=base+suffix
    path=device/(name+'.json')
    if not path.is_file():cli.error('Missing '+str(path))
    data=json.loads(path.read_text())['keys']
    if len(data)!=32:cli.error('Expected 32 keys in '+name)
    items=[]
    for cell in data:
        if not cell:
            items.append(None)
            continue
        action=cell['action']
        aid=action.get('uuid',action.get('UUID',''))
        if not aid.startswith(uid+'.') or aid==slot:
            items.append(None)
            continue
        opts=dict(cell.get('settings') or {})
        opts.update(sd_profile='StarDeck XL',sd_page=int(suffix) if suffix.isdigit() else 5)
        if aid.endswith('.state-toggle') and not opts.get('toggle_style'):opts['toggle_style']='switch'
        items.append(dict(action=aid,settings=opts))
    pages[name]=items
states=[dict(Image='imgs/key/page-nav-0',ShowTitle=False)]
decl=dict(UUID=slot,Name='XL Auto slot',Tooltip='Live binding from OrbitPanel XL layouts',Controllers=['Keypad'],Icon='imgs/actions/page-nav',States=states,SupportedInMultiActions=False,DisableAutomaticStates=True,VisibleInActionsList=False,PropertyInspectorPath='propertyinspector/pi.html')
manifest['Actions']=[a for a in manifest['Actions'] if a['UUID']!=slot]+[decl]
manifest['Version']='1.0.2.0'
prefix='plugins/'+uid+'/'
disk=dict(decl,plugin=uid,Icon=prefix+'imgs/actions/page-nav.png',PropertyInspectorPath=prefix+'propertyinspector/pi.html',States=[dict(Image='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVQIW2NgYGD4DwABBAEAwS2OUAAAAABJRU5ErkJggg==',ShowTitle=False)])
keys=[dict(action=disk,context=f'Keypad.{i}.0',current_state=0,states=disk['States'],settings=dict(pages={k:v[i] for k,v in pages.items()})) for i in range(32)]
html=(plug/files[2]).read_text()
js=(plug/files[3]).read_text()
if slot not in html:
    marker='<section data-action="'+uid+'.page-nav"'
    if marker not in html:cli.error('Inspector version mismatch')
    html=html.replace(marker,'<section data-action="'+slot+'" hidden><p class="hint">XL Auto follows live telemetry. Edit the numbered XL profiles and rerun upgrade.py to refresh the keys.</p></section>\n'+marker)
    js=js.replace('global.hidden = !(section &&','global.hidden = !sameAction("'+slot+'") && !(section &&')
if auto.exists() and slot not in auto.read_text():cli.error('Move your existing custom XL-Auto profile aside first.')
backup=root/'orbitpanel-backups'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
backup.mkdir(parents=True)
(backup/'device').write_text(device.name)
for f in files:
    (backup/f).parent.mkdir(exist_ok=True)
    shutil.copy2(plug/f,backup/f)
if auto.exists():shutil.copy2(auto,backup/auto.name)
try:
    atomic(plug/files[0],(here/'orbitpanel').read_bytes(),0o755)
    atomic(plug/files[1],json.dumps(manifest,indent=2).encode())
    atomic(plug/files[2],html.encode())
    atomic(plug/files[3],js.encode())
    atomic(auto,json.dumps(dict(keys=keys,sliders=[],infobars=[])).encode())
except BaseException:
    restore(backup)
    raise
print('Backup',backup)
print('Restart OpenDeck and select OrbitPanel-XL-Auto on',device.name)
