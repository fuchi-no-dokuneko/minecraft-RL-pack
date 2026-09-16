import json,time
from pathlib import Path
import psutil

path=Path('client-observer/.local-tool-app/capture/observer-ready.json')
deadline=time.monotonic()+150
while True:
    try:
        data=json.loads(path.read_text());process=psutil.Process(data['pid'])
        if 'net.fabricmc.devlaunchinjector.Main' in process.cmdline() and process.create_time()*1000<data['time_ms']:
            print(json.dumps(data));break
    except (OSError,ValueError,psutil.Error):pass
    if time.monotonic()>deadline:raise TimeoutError('OBSERVER_LOGIN_TIMEOUT')
    time.sleep(.2)
