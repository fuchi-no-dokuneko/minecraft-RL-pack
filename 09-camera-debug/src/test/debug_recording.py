"""Curated UAT uses native framebuffer recordings with displayed debug facts."""
import json,time
from pathlib import Path
import uat_recording as recorder
from debug_probe import DATA,MEDIA

recorder.MEDIA=MEDIA


def prepare():
    control=DATA/'recording-control.json'
    assert not control.exists() or not json.loads(control.read_text()).get('enabled'), 'Recording active'
    target=MEDIA/'recordings';target.mkdir(parents=True,exist_ok=True)
    link=DATA/'recordings'
    if link.is_symlink() and link.resolve()!=target.resolve():link.unlink()
    if not link.exists():link.symlink_to(target,target_is_directory=True)
    assert link.resolve()==target.resolve()


def start(name):
    prepare();recorder.start(name)


def stop(name):
    result=recorder.stop(name)
    rows=[json.loads(line) for line in (DATA/'recordings'/name/'frames.jsonl').read_text().splitlines()]
    matched=[]
    for row in rows:
        debug=row.get('debug')
        if debug and debug.get('enabled') and debug.get('status')=='SNAPSHOT READY':
            assert all(row[k]==debug[k] for k in ['world_uuid','incarnation','episode_id','tick','view_seq'])
            assert debug['lines'];matched.append(row['frame_index'])
    assert matched,'No recorded frame has matching visible debug text'
    result.update(debug_ready_frames=len(matched),debug_frames=matched,total_frames=len(rows))
    (DATA/'recordings'/name/'debug-verification.json').write_text(json.dumps(result,indent=2))
    return result
