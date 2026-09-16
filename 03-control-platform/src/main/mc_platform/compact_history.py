"""Offline request-cache maintenance with an intact local archive."""
import argparse,json,sqlite3,time
from pathlib import Path
from mc_contracts.process import owned
from .history import History
from .history_retention import retain
from .history_stats import counts,protected


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('database','worlds','archive','report'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--limit',type=int,default=256);a=p.parse_args()
    if owned(a.database.parent/'process.json'):
        p.error('Stop control-platform before compacting its request history')
    if not a.database.is_file() or a.archive.exists() or a.limit<1:
        p.error('Database must exist; archive must be new; limit must be positive')
    worlds=json.loads(a.worlds.read_text())['worlds']
    assert worlds and all(w['connected'] and type(w['incarnation']) is int and w['incarnation']>0 for w in worlds)
    started=time.monotonic();before_bytes=a.database.stat().st_size
    a.archive.parent.mkdir(parents=True,exist_ok=True)
    source=sqlite3.connect(a.database);archive=sqlite3.connect(a.archive)
    before=counts(source);guard=protected(source,worlds)
    source.backup(archive)
    assert counts(archive)==before
    assert archive.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    source.close();archive.close()
    h=History(a.database,result_limit=a.limit);changes=dict(retired=0,expired=0)
    for world in worlds:
        while True:
            changed=retain(h.db,world['world_uuid'],world['incarnation'],a.limit,batch=10000)
            for key,value in changed.items():changes[key]+=value
            if not any(changed.values()):break
    assert protected(h.db,worlds)==guard
    h.db.execute('VACUUM');h.db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    assert protected(h.db,worlds)==guard
    assert h.db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    after=counts(h.db);h.db.close()
    report=dict(before=before,after=after,changes=changes,limit=a.limit,
        before_bytes=before_bytes,after_bytes=a.database.stat().st_size,
        archive=str(a.archive),archive_bytes=a.archive.stat().st_size,
        protected_identities_equal=True,integrity='ok',seconds=time.monotonic()-started)
    a.report.parent.mkdir(parents=True,exist_ok=True)
    a.report.write_text(json.dumps(report,indent=2));print(json.dumps(report))


if __name__=='__main__':main()
