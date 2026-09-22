import json
import os
from .models import AdapterError


def credential(path):
    value=os.environ.get('TYPESAFE_API_KEY', '')
    if not value and path.is_file():
        for line in path.read_text().splitlines():
            key, _, item=line.partition('=')
            if key.strip()=='TYPESAFE_API_KEY':value=item.strip().strip('\"\'')
    if not value:raise AdapterError('JEV_KEY_MISSING')
    return value


class ApiState:
    def __init__(self, path, maximum):
        self.path, self.maximum=path,maximum
        self.data=json.loads(path.read_text()) if path.exists() else dict(
            failures=0, attempts=0, blocked=False, reason='')

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary=self.path.with_suffix('.tmp')
        temporary.write_text(json.dumps(self.data, indent=2))
        temporary.replace(self.path)

    def begin(self):
        if self.data['blocked']:raise AdapterError('JEV_BLOCKED', **self.data)
        self.data['attempts']+=1
        self.save()

    def failed(self, reason, connection=False):
        self.data['failures']+=1
        self.data.update(reason=reason, blocked=connection or self.data['failures']>=self.maximum)
        self.save()

    def success(self):
        self.data.update(failures=0, reason='')
        self.save()
