"""Use Minecraft F2; never capture another monitor or browser."""
import shutil,sys,time
from pathlib import Path
from native_keys import Keys


def capture(target):
    app=Path(__file__).resolve().parents[2]
    folder=app/'.local-tool-app/runtime-uat/screenshots'
    before=set(folder.glob('*.png'));keys=Keys()
    try:keys.focus();keys.tap('F2')
    finally:keys.close()
    deadline=time.monotonic()+10
    while time.monotonic()<deadline:
        files=set(folder.glob('*.png'))-before
        if files:
            source=max(files,key=lambda p:p.stat().st_mtime_ns)
            from PIL import Image
            try:
                with Image.open(source) as im:im.verify()
            except (OSError,SyntaxError):time.sleep(.1);continue
            target=Path(target);target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,target);print(target);return target
        time.sleep(.1)
    raise RuntimeError('NATIVE_F2_CAPTURE_TIMEOUT')


if __name__=='__main__':capture(sys.argv[1])
