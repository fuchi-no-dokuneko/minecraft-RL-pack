import time
import psutil


def stopped(process,seconds):
    deadline=time.monotonic()+seconds
    while True:
        try:
            if not process.is_running() or process.status()==psutil.STATUS_ZOMBIE:
                try:process.wait(0)
                except psutil.TimeoutExpired:pass
                return True
        except psutil.NoSuchProcess:return True
        if time.monotonic()>=deadline:return False
        time.sleep(.05)


def terminate(process,seconds=5):
    try:
        process.terminate()
        if stopped(process,seconds):return
        process.kill()
        if not stopped(process,5):raise psutil.TimeoutExpired(5,pid=process.pid)
    except psutil.NoSuchProcess:pass
