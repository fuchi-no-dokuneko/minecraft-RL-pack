import fcntl
import os
from pathlib import Path


class EventCounter:
    """Reserve durable ID ranges before publishing events."""
    def __init__(self, path=None):
        self.path=Path(path) if path is not None else None
        self.current=self.limit=0
        if self.path is not None:
            self.reserve()

    def reserve(self):
        path=self.path
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.with_suffix('.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            base=int(path.read_text()) if path.exists() else 0
            if base<0:
                raise ValueError('Invalid stored event cursor')
            limit=base+10000
            staged=path.with_suffix(f'.{os.getpid()}.tmp')
            try:
                with staged.open('w') as output:
                    output.write(str(limit)+'\n');output.flush();os.fsync(output.fileno())
                os.replace(staged,path)
                directory=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
                try:
                    os.fsync(directory)
                finally:
                    os.close(directory)
            finally:
                staged.unlink(missing_ok=True)
            self.current,self.limit=base,limit

    def take(self):
        if self.path is not None and self.current>=self.limit:
            self.reserve()
        self.current+=1
        return self.current
