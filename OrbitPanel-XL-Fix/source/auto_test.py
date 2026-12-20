import json,subprocess,sys,time,grpc
from pathlib import Path
from websockets.sync.server import serve
from concurrent.futures import ThreadPoolExecutor
from sc.game.telemetry.v1 import api_pb2 as api, api_pb2_grpc as rpc
root=Path(sys.argv[1]).resolve()
uid='io.local.orbitpanel'
path=root/'plugins'/uid
slots=json.loads((root/'profiles/XL/OrbitPanel-XL-Auto.json').read_text())['keys']
seat=(1,0,0)
actions=[]
class Game(rpc.GameTelemetryServiceServicer):
    def ListTriggerableActions(self,r,c):
        return api.ListTriggerableActionsResponse(actions=[api.TriggerableAction(action_name=n) for n in ['toggle_flashlight','v_atc_request']])
    def TelemetryStream(self,r,c):
        i=0
        while c.is_active():
            frame=api.TelemetryStreamResponse()
            i+=1
            frame.header.sequence=i
            a=frame.actor.state
            a.locomotion,a.crew_role,a.operator_mode=seat
            yield frame
            time.sleep(.05)
    def TriggerGameAction(self,r,c):
        actions.append(r.action_name)
        return api.TriggerGameActionResponse(status=1)
server=grpc.server(ThreadPoolExecutor(max_workers=4))
rpc.add_GameTelemetryServiceServicer_to_server(Game(),server)
port=server.add_insecure_port('127.0.0.1:0')
server.start()
errors=[]
def exercise(ws):
    global seat
    def receive():
        e=json.loads(ws.recv(timeout=4))
        assert e['event'] not in ('switchProfile','switchToProfile')
        if e['event']=='logMessage':
            msg=e['payload']['message']
            if 'appeared' not in msg and 'disappeared' not in msg:print(msg[:155],flush=True)
        return e
    def send(**kw):ws.send(json.dumps(kw))
    assert receive()['event']=='registerPlugin'
    while receive()['event']!='getGlobalSettings':pass
    settings=dict(port=port,host='127.0.0.1',log_level='info',passphrase_from_game=False,passphrase='red-blue-green',auto_profile_switch=True,profile_switch_delay=0.1)
    send(event='didReceiveGlobalSettings',payload=dict(settings=settings))
    def key(i,event):
        cell=slots[i]
        send(event=event,device='XL',action=uid+'.xl-slot',context='XL.OrbitPanel-XL-Auto.'+cell['context'],payload=dict(controller='Keypad',settings=cell['settings'],coordinates=dict(row=i//8,column=i%8),state=0,isInMultiAction=False))
    for i in range(32):key(i,'willAppear')
    def tap(i):
        key(i,'keyDown')
        key(i,'keyUp')
    def wait_page(name):
        start=time.monotonic()
        active=False
        while time.monotonic()-start<6:
            e=receive()
            if e['event']=='logMessage' and ('XL Auto active OrbitPanel-XL-'+str(name)) in e['payload']['message']:active=True
            if active and e['event']=='setImage' and e['payload'].get('image'):return
        raise AssertionError(name)
    wait_page(4)
    for new,expected in [((3,1,2),0),((3,3,2),1),((3,2,4),2),((3,1,7),6),((3,1,11),7),((3,1,6),8),((1,0,0),4)]:
        seat=new
        wait_page(expected)
    assert not actions,actions
    tap(24);wait_page(5)
    tap(3);wait_page('HAPPY')
    tap(0);wait_page(5)
    tap(16);wait_page(4)
    assert not actions
    tap(27)
    start=time.monotonic()
    while not actions and time.monotonic()-start<3:receive()
    assert actions==['toggle_flashlight'],actions
    print('PASS: eight automatic pages, four manual transitions, one deliberate game action')
def handle(ws):
    try:exercise(ws)
    except Exception as e:errors.append(e)
    finally:ws.close()
with serve(handle,'127.0.0.1',0) as srv,ThreadPoolExecutor() as pool:
    pool.submit(srv.serve_forever)
    try:
        info=dict(application=dict(language='en',platform='linux',version='7.1.0'),devices=[dict(id='XL',name='XL',type=2,size=dict(rows=4,columns=8))],plugin=dict(uuid=uid,version='1.0.2.0'),devicePixelRatio=0,colors={})
        subprocess.run([str(path/'orbitpanel'),'-port',str(srv.socket.getsockname()[1]),'-pluginUUID',uid,'-registerEvent','registerPlugin','-info',json.dumps(info)],cwd=path,timeout=35,check=True)
    finally:srv.shutdown();server.stop(0)
if errors:raise errors[0]
