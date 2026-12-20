"""Package smoke test. Run adjacent to OrbitPanel/ with websockets >= 14."""
import json,subprocess,sys,tempfile
from pathlib import Path
from websockets.sync.server import serve
from concurrent.futures import ThreadPoolExecutor
import time

uid='io.local.orbitpanel'
root=Path(__file__).resolve().parent/'OrbitPanel'
def validate():
    installed=json.loads((root/uid/'manifest.json').read_text())
    ids={a['UUID'] for a in installed['Actions']}
    assert len(ids)==22 and installed['OS']==[{'Platform':'linux'}]
    count=0
    for p in (root/'layouts').glob('*/*.json'):
        obj=json.loads(p.read_text())
        for k,c in [('keys','Keypad'),('sliders','Encoder')]:
            for i,a in enumerate(obj[k]):
                if not a:continue
                assert a['context']==f'{c}.{i}.0'
                assert a['action']['UUID'] in ids
                assert a['current_state']<len(a['states'])
                for st in a['states']:assert (root/st['Image'].removeprefix('plugins/')).is_file()
                if 'orbit_target' in a['settings']:assert p.with_name(a['settings']['orbit_target']+'.json').is_file()
                count+=1
    print('Validated placements',count)
def handle(ws):
    def send(**kw):ws.send(json.dumps(kw))
    def receive():return json.loads(ws.recv(timeout=6))
    assert receive()==dict(event='registerPlugin',uuid=uid)
    while receive()['event']!='getGlobalSettings':pass
    send(event='didReceiveGlobalSettings',payload={'settings':{'demo_mode':'data','passphrase_from_game':False,'auto_profile_switch':False}})
    def show(dev,profile,item):
        c,p,_=item['context'].split('.')
        msg=dict(action=item['action']['UUID'],context=f"{dev}.{profile}."+item['context'],device=dev,payload=dict(controller=c,coordinates=dict(row=0,column=int(p)),settings=item['settings'],state=0,isInMultiAction=False))
        send(event='willAppear',**msg)
        return msg
    plus=json.loads((cfg/'profiles/A/OrbitPanel-Plus-0.json').read_text())
    gauge=show('A','OrbitPanel-Plus-0',plus['keys'][5])
    dial=show('A','OrbitPanel-Plus-0',plus['sliders'][0])
    xl=json.loads((cfg/'profiles/B/OrbitPanel-XL-5.json').read_text())
    folder=show('B','OrbitPanel-XL-5',next(a for a in xl['keys'] if a and 'orbit_target' in a['settings']))
    send(event='keyDown',**folder)
    seen=set()
    start=time.monotonic()
    while time.monotonic()-start<8:
        e=receive()
        if e['event']=='switchProfile':
            assert e['device']=='B' and e['profile']==folder['payload']['settings']['orbit_target']
            seen.add('folder')
        if e['event']=='setImage' and e['context']==gauge['context'] and 'data:image/png' in str(e):seen.add('gauge')
        if e['event']=='setFeedback' and e['context']==dial['context'] and 'data:image/png' in str(e):seen.add('dial')
        if len(seen)==3:break
    assert len(seen)==3,seen
    pilot=show('B','OrbitPanel-XL-5',next(a for a in xl['keys'] if a and a['settings'].get('nav_page')==1))
    send(event='keyDown',**pilot)
    while time.monotonic()-start<10:
        e=receive()
        if e['event']=='switchProfile':
            assert e['device']=='B' and e['profile']=='OrbitPanel-XL-0'
            break
    else:raise AssertionError('no flight switch')
    print('Passed registration, global settings, gauge, dial and XL folder navigation')
def run(ws):
    try:handle(ws)
    except BaseException as e:errors.append(e)
    finally:ws.close()
validate()
errors=[]
with tempfile.TemporaryDirectory() as tmp:
    cfg=Path(tmp)
    devices=[]
    for dev,model,t,r,c in [('A','plus',7,2,4),('B','xl',2,4,8)]:
        (cfg/'profiles'/dev).mkdir(parents=True)
        devices.append(dict(id=dev,name=model,type=t,size=dict(rows=r,columns=c)))
        cmd=[sys.executable,str(root/'install.py'),'--config',tmp,'--device',dev,'--model',model]
        subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL)
        subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL)
    path=cfg/'plugins'/uid
    with serve(run,'127.0.0.1',0) as srv, ThreadPoolExecutor() as pool:
        pool.submit(srv.serve_forever)
        try:
            info=dict(application=dict(language='en',platform='linux',version='7.1.0'),devices=devices,plugin=dict(uuid=uid,version='1.0.1.0'),devicePixelRatio=0,colors={})
            subprocess.run([str(path/'orbitpanel'),'-port',str(srv.socket.getsockname()[1]),'-pluginUUID',uid,'-registerEvent','registerPlugin','-info',json.dumps(info)],cwd=path,timeout=14,check=True)
        finally:srv.shutdown()
if errors:raise errors[0]
