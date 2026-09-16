import shutil
import zipfile


def install(source, destination):
    staged=destination.with_suffix('.jar.part')
    try:
        shutil.copy2(source,staged)
        with zipfile.ZipFile(staged) as archive:
            required={'fabric.mod.json','mc/runtime/Core.class'}
            if not required.issubset(archive.namelist()):
                raise RuntimeError('Runtime build incomplete: finish build.sh build before starting a world')
            if archive.testzip() is not None:
                raise RuntimeError('Runtime JAR is incomplete')
        staged.replace(destination)
    finally:
        staged.unlink(missing_ok=True)
