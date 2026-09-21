from contextlib import contextmanager
from functools import wraps
import fcntl


@contextmanager
def locked(root):
    folder=root/'02-minecraft-runtime/data';folder.mkdir(parents=True,exist_ok=True)
    with (folder/'.instances.lock').open('a') as handle:
        fcntl.flock(handle,fcntl.LOCK_EX)
        try:yield
        finally:fcntl.flock(handle,fcntl.LOCK_UN)


def serialized(function):
    @wraps(function)
    def call(self,*args,**kwargs):
        with locked(self.root):return function(self,*args,**kwargs)
    return call
