"""Build a native OpenDeck directory and portable DiskProfile templates."""
import json, shutil, sys, tomllib, zipfile
from pathlib import Path
from copy import deepcopy

old='com.cloudimperiumgames.stardeck'
uid='io.local.orbitpanel'
src=Path(old+'.sdPlugin')
out=Path('../OrbitPanel')
dst=out/uid
dst.mkdir(parents=True,exist_ok=True)
def save(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2)+'\n')
def rename(s):
    return s.replace(old,uid).replace('StarDeck','OrbitPanel')
for folder in ('assistant','propertyinspector','layouts','imgs'):
    shutil.copytree(src/folder,dst/folder,dirs_exist_ok=True)
    if folder!='imgs':
        for f in (dst/folder).rglob('*'):
            if f.is_file():
                s=rename(f.read_text()).replace('Windows only.', 'Requires ydotool and ydotoold.').replace('id="install-profiles">Install','id="install-profiles">Open profiles').replace('The Stream Deck app asks before it adds the profile for each connected deck.', 'Install layouts with install.py first. This opens the installed pages.').replace('Read the passphrase from the game','Read from the game folder chosen during installation')
                f.write_text(s)
shutil.copy2(sys.argv[1],dst/'orbitpanel')
m=json.loads(rename((src/'manifest.json').read_text()))
for k in ('CodePathWin','Profiles','Software'): m.pop(k,None)
m.update(Author='OrbitPanel community port (unofficial)',OS=[{'Platform':'linux'}],CodePath='orbitpanel',CodePathLin='orbitpanel',ApplicationsToMonitor={'linux':['StarCitizen.exe','StarCitizenDev.exe']})
save(dst/'manifest.json',m)
for f in ['LICENSE','NOTICE','TRADEMARKS.md','THIRD_PARTY_LICENSES.md','THIRD_PARTY_NOTICES.txt','tools/sc-icons/LICENSE.md','crates/sc-streamdeck/assets/fonts/OFL.txt','LICENSES/LicenseRef-AudimatMono.txt']:
    target=dst/'notices'/f
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(f,target)
actions={a['UUID']:a for a in m['Actions']}
def icon(name):
    for ext in ('@2x.png','.png','.svg',''):
        if (dst/(name+ext)).is_file():return f'plugins/{uid}/{name}{ext}'
    raise ValueError(name)
def instance(item,controller,pos,base,page,profile):
    action=item['UUID'].replace(old,uid)
    settings=item['Settings']
    if action.startswith('com.elgato.'):
        back=action.endswith('backtoparent')
        title='BACK' if back else item['States'][0]['Title']
        target=str(page) if back else title
        action=uid+'.page-nav'
        settings=dict(nav_label=title,orbit_target=base+target,sd_page=page,sd_profile=profile)
    a=deepcopy(actions[action])
    a['plugin']=uid
    a['PropertyInspectorPath']=f'plugins/{uid}/'+m['PropertyInspectorPath']
    a['Icon']=icon(a['Icon'])
    for state in a['States']:state['Image']=icon(state['Image'])
    if 'Encoder' in a:
        assert (dst/a['Encoder']['layout']).is_file()
    return dict(action=a,context=f'{controller}.{pos}.0',states=a['States'],settings=settings,current_state=item['State'])
index={}
for device in tomllib.loads(Path('profiles.toml').read_text())['device']:
    model=device['id']
    spec=tomllib.loads(Path("profiles",device.get('twin_of',model)+'.toml').read_text())
    profile=device.get('twin_name',spec['name'])
    base='OrbitPanel-'+profile.removeprefix('StarDeck ').replace(' ','-')+'-'
    pages={}
    with zipfile.ZipFile(src/'profiles'/(profile+'.streamDeckProfile')) as z:
        for name in z.namelist():
            if not name.endswith('/manifest.json'):continue
            obj=json.loads(z.read(name))
            controllers=obj.get('Controllers',[])
            items=[v for c in controllers for v in (c['Actions'] or {}).values()]
            if not items:continue
            page=next(v['Settings']['sd_page'] for v in items if 'sd_page' in v['Settings'])
            folder=any(v['UUID'].endswith('backtoparent') for v in items)
            key=base+(obj['Name'].upper() if folder else str(page))
            assert key not in pages
            pages[key]=obj['Name']
            data=dict(keys=[None]*device['keys'],sliders=[None]*device.get('encoders',0),infobars=[])
            for c in controllers:
                enc=c['Type']=='Encoder'
                for xy,it in (c['Actions'] or {}).items():
                    x,y=map(int,xy.split(','))
                    pos=device['dial_positions'].index(xy) if enc and 'dial_positions' in device else y*device['columns']+x
                    slots=data['sliders' if enc else 'keys']
                    assert slots[pos] is None
                    slots[pos]=instance(it,c['Type'],pos,base,page,profile)
            save(out/'layouts'/model/(key+'.json'),data)
    assert len(pages)==len(spec['page'])+len(spec.get('folder',[]))
    index[model]=pages
save(out/'layouts/index.json',index)
print(len(actions),'actions and',sum(map(len,index.values())),'layouts')
