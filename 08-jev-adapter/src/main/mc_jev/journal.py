import json
import logging
from logging.handlers import RotatingFileHandler


class Journal:
    def __init__(self, path):
        path.parent.mkdir(parents=True,exist_ok=True)
        self.logger=logging.getLogger('mc_jev.requests.'+str(path))
        self.logger.setLevel(logging.INFO);self.logger.propagate=False
        handler=RotatingFileHandler(path,maxBytes=16*1024*1024,backupCount=3)
        handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(handler)

    def write(self, value):
        self.logger.info(json.dumps(value,ensure_ascii=False))
