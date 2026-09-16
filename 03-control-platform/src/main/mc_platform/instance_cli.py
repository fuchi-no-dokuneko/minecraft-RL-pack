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
    args = parser.parse_args()
    manager = InstanceManager(args.root)
    if args.stop:
        result = manager.stop(args.name)
    elif args.status:
        result = manager.status(args.name)
    else:
        result = manager.start(args.name, args.port,args.composition)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
