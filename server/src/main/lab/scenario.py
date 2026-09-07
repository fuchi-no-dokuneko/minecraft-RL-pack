import json
import yaml
from .paths import ROOT
from .rpc import Client

if __name__=='__main__':
    scenario=yaml.safe_load((ROOT/'server/config/content-config/scenario.yaml').read_text())
    c=Client()
    try:
        print(json.dumps(c.call('InitScenario',data=scenario)))
    finally:
        c.close()
