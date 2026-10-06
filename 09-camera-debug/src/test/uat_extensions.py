"""Link separately reviewed additions to their UAT sections."""
import json
from pathlib import Path


def read(root,code):
    result=[]
    for name in {'U24':['mcp-images'],'U31':['mcp-tags','jev']}.get(code,[]):
        path=root/'extensions'/(name+'.json');record=json.loads(path.read_text())
        evidence=[str(path),record['evidence']]
        evidence += [record[k] for k in ('schema_receipt','fail_stop_evidence') if k in record]
        assert all(Path(p).is_file() for p in evidence),evidence
        assert record['status'] in {'PASS','FAIL','BLOCKED'}
        result.append(dict(extension=name,status=record['status'],evidence=evidence))
    return result
