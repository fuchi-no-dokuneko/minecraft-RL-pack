import argparse
import json
from pathlib import Path
from .instances import InstanceManager


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("name", nargs="?", default="a")
    parser.add_argument("--port", type=int, default=25565)
    parser.add_argument("--composition",choices=["full","control"],default="full")
    parser.add_argument("--stop", action="store_true")
    parser.add_argument("--status", action="store_true")
    parser.add_argument('--force',action='store_true')
    parser.add_argument('--view-distance',type=int)
    parser.add_argument('--simulation-distance',type=int)
    args = parser.parse_args()
    manager = InstanceManager(args.root)
    if args.stop:
        result = manager.stop(args.name)
    elif args.status:
        result = manager.status(args.name)
    else:
        settings={k:getattr(args,k) for k in ('view_distance','simulation_distance') if getattr(args,k) is not None}
        result = manager.start(args.name, args.port,args.composition,settings,args.force)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
