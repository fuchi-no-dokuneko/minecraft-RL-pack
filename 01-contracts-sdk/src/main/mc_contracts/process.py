import argparse
import json
import os
import re
from pathlib import Path
import signal
import subprocess
import sys
import psutil


def context_id(value):
    if not re.fullmatch('[a-z0-9_-]{1,9}',value):
        raise argparse.ArgumentTypeError('context requires 1–9 lowercase letters, digits, _ or -')
    return value


def owned(state):
    if not state.exists():
        return None
    data = json.loads(state.read_text())
    try:
        p = psutil.Process(data["pid"])
        return p if p.create_time() == data["created"] and p.status() != "zombie" else None
    except psutil.NoSuchProcess:
        return None


def stop(p,preserve_detached=False,grace_seconds=12):
    if p:
        children = p.children(recursive=True)
        if preserve_detached:
            selected=[]
            for child in children:
                try:
                    if os.getpgid(child.pid)==p.pid:selected.append(child)
                except ProcessLookupError:pass
            children=selected
        os.killpg(p.pid, signal.SIGTERM)
        try:
            p.wait(grace_seconds)
        except psutil.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            p.wait(5)
        _, remaining = psutil.wait_procs(children, timeout=2)
        for child in remaining:
            try:
                child.kill()
            except psutil.NoSuchProcess:
                pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("app", type=Path)
    parser.add_argument("module")
    parser.add_argument("--stop", action="store_true")
    parser.add_argument("--status", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument('--preserve-detached',action='store_true')
    parser.add_argument("--context", type=context_id)
    args = parser.parse_args()
    data = args.app / "data"
    if args.context:
        data /= args.context
    data.mkdir(parents=True, exist_ok=True)
    state = data / "process.json"
    p = owned(state)
    if args.stop:
        stop(p,args.preserve_detached)
        state.unlink(missing_ok=True)
        print("STOPPED")
        return
    if args.status or p:
        print(json.dumps({"running": bool(p), "pid": p.pid if p else None}))
        return
    from .ports import check_ports
    check_ports(args.app, args.force)
    env = dict(os.environ, MC_APP=str(args.app), MC_CONTEXT=args.context or "")
    with (data / "console.log").open("ab") as log:
        child = subprocess.Popen([sys.executable, "-m", args.module], cwd=args.app,
            env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    state.write_text(json.dumps({"pid": child.pid,
        "created": psutil.Process(child.pid).create_time()}))
    print(json.dumps({"status": "STARTING", "pid": child.pid, "log": str(data / "console.log")}))


if __name__ == "__main__":
    main()
