import json
import threading
import time
from .native_session import NativeSession
from .native_state import publish, storage_query
from .native_camera import configure


def run(folder,url,stop):
    inbox=folder/'input'
    inbox.mkdir(exist_ok=True)
    for path in inbox.glob('*.json'):path.unlink()
    session=NativeSession(url)
    refreshed=heartbeat=0
    try:
        while not stop.wait(.025):
            try:
                now=time.monotonic()
                if now-refreshed>.25:
                    view=json.loads((folder/'view.json').read_text())
                    worlds=session.client.worlds()
                    world=next(w for w in worlds if w['world_uuid']==view['world_uuid'] and w['connected'])
                    if session.world and (world['incarnation'],world['episode_id'])!=(session.world['incarnation'],session.world['episode_id']):
                        session.env='';session.lease=None;session.actor=None
                        session.feedback=''
                        session.receipt={}
                    session.world=world
                    session.call('Observe');refreshed=now;publish(folder,session)
                if now-heartbeat>1:
                    session.heartbeat();heartbeat=now
                for path in sorted(inbox.glob('*.json'))[:8]:
                    value=json.loads(path.read_text());path.unlink()
                    if time.time()*1000-value['sent_ms']>1000:continue
                    if not session.world or value['episode_id']!=session.world['episode_id']:continue
                    op=value['operation']
                    if op=='acquire':session.acquire(value['actor_uuid'])
                    elif op=='release':session.release()
                    elif op=='input':session.input(value)
                    elif op=='storage_query':storage_query(session,value)
                    elif op=='camera':configure(session,value)
                    publish(folder,session)
            except (FileNotFoundError,StopIteration):
                session.code='WAITING_FOR_WORLD';publish(folder,session);stop.wait(.2)
            except Exception as error:
                print('NATIVE_INPUT_ERROR',repr(error),flush=True)
                session.code='INPUT_UNAVAILABLE';publish(folder,session);stop.wait(.2)
    finally:
        try:session.release()
        except Exception:pass
        session.client.close()


def start(folder,url):
    stop=threading.Event()
    thread=threading.Thread(target=run,args=(folder,url,stop),daemon=True)
    thread.start()
    return stop,thread
