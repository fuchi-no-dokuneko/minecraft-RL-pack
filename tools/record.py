"""Record an actual command, exit code and compressed output."""
import hashlib
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
import time

label, *command = sys.argv[1:]
if not command:
    raise SystemExit('Usage: record.py LABEL COMMAND ...')
root = Path(__file__).resolve().parents[1]
out = root / 'evidence' / 'commands'
out.mkdir(parents=True, exist_ok=True)
stamp = f'{time.time_ns()}-{label}'
source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
artifacts={}
for name in ('a','b'):
    jar=root/f'runtime/{name}/mods/minecraft-rl.jar'
    if jar.exists():artifacts[name]=hashlib.sha256(jar.read_bytes()).hexdigest()
begin = time.monotonic()
env = os.environ.copy()
env['GRADLE_USER_HOME'] = str(root / '.local-tool/gradle-cache')
env['UV_CACHE_DIR'] = str(root / '.local-tool/uv-cache')
with gzip.open(out / f'{stamp}.log.gz', 'wb') as log:
    tail = []
    try:
        p = subprocess.Popen(command, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, env=env)
        for line in iter(p.stdout.readline, b''):
            log.write(line);log.flush()
            tail = (tail + [line.decode(errors='replace')])[-12:]
        code = p.wait()
    except OSError as exc:
        code=126 if isinstance(exc,PermissionError) else 127
        tail=[str(exc)+'\n'];log.write(tail[0].encode())
result = dict(source_commit=source_commit,runtime_artifacts_before=artifacts,command=command, cwd=os.getcwd(), uid=os.getuid(),
              exit_code=code, seconds=time.monotonic()-begin,
              output=f'evidence/commands/{stamp}.log.gz')
(out / f'{stamp}.json').write_text(json.dumps(result, indent=2)+'\n')
print(''.join(tail)[-3500:])
print(json.dumps(result))
raise SystemExit(code)
