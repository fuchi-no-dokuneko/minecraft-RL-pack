import json
from pathlib import Path


def catalog():
    folder=Path(__file__).resolve().parents[3]/"config/content-config/capabilities"
    names=json.loads((folder/"index.json").read_text())
    return [json.loads((folder/name).read_text()) for name in names]
