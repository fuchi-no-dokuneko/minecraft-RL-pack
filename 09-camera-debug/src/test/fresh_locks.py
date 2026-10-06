"""Consume existing closing locks; never regenerate them during the rebuild."""
import hashlib,json,shutil,zipfile


def loom_hashes(directory):
    rows={}
    for path in directory.rglob('*.jar'):
        with zipfile.ZipFile(path) as jar:
            contents={r.filename:hashlib.sha256(jar.read(r)).hexdigest()
                for r in jar.infolist() if not r.is_dir()}
        rows[str(path.relative_to(directory))]=hashlib.sha256(
            json.dumps(contents,sort_keys=True).encode()).hexdigest()
    assert rows,directory
    return rows


def verify_loom(target,app,out):
    expected=json.loads((target/app/'loom-content.json').read_text())
    actual=loom_hashes(target/app/'.gradle/loom-cache/remapped_mods')
    assert actual==expected,('Remapped dependency contents changed',app)
    (out/(app+'-loom.json')).write_text(json.dumps(dict(status='PASS',content_sha256=actual),indent=2))


def gradle_locks(root,target):
    source=root/'fan-out/uat20261006-run/closure/gradle'
    rows={}
    for app in ['02-minecraft-runtime','06-camera-runtime','09-camera-debug']:
        for name in ['gradle.lockfile','gradle/verification-metadata.xml','loom-content.json']:
            prior=source/app/name
            assert prior.is_file(),prior
            dest=target/app/name;dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(prior,dest)
            rows[str(prior.relative_to(root))]=hashlib.sha256(prior.read_bytes()).hexdigest()
    return rows
