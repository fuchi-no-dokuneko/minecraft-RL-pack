from pathlib import Path
from PIL import Image


def build():
    root=Path(__file__).resolve().parent/'resources/resourcepacks/training/assets/minecraft/textures'
    # Original procedural palette: opaque checker pixels; no copied artwork.
    for name,size,colors in [
        ('block/gold_block.png',(16,16),[(240,24,196),(160,16,132)]),
        ('block/diamond_block.png',(16,16),[(24,230,240),(16,145,160)]),
        ('entity/witch.png',(64,128),[(240,80,24),(150,40,16)])]:
        image=Image.new('RGBA',size)
        image.putdata([(*colors[(x//4+y//4)%2],255) for y in range(size[1]) for x in range(size[0])])
        path=root/name;path.parent.mkdir(parents=True,exist_ok=True);image.save(path)


if __name__=='__main__':build()
