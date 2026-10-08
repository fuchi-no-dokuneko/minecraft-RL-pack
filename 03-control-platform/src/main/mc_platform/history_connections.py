"""Each history worker owns a connection; WAL readers do not share transactions."""
import sqlite3
import threading
from uuid import uuid4


class Connections:
    def connections(self,path):
        self._uri=str(path)==':memory:'
        self._path=f'file:history-{uuid4()}?mode=memory&cache=shared' if self._uri else str(path)
        self._local=threading.local()
        self._writes=threading.RLock()

    @property
    def db(self):
        if not hasattr(self._local,'db'):
            self._local.db=sqlite3.connect(self._path,uri=self._uri)
        return self._local.db
