from PIL import Image


def pixels(path,meta):
    if meta.get('source_encoding')=='raw-rgb':
        data=path.with_suffix('.rgb').read_bytes()
    else:
        with Image.open(path.with_suffix('.png')) as image:
            if image.size!=(256,256):raise ValueError('invalid framebuffer dimensions')
            data=image.convert('RGB').tobytes()
    if len(data)!=196608:raise ValueError('invalid RGB payload size')
    return data


def move(path,target):
    target.mkdir(exist_ok=True)
    for suffix in ('.png','.rgb','.json'):
        source=path.with_suffix(suffix)
        if source.exists():source.replace(target/source.name)
