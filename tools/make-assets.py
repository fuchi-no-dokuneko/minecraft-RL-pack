"""Generate original deterministic test textures and resource definitions."""
import json
from pathlib import Path
from PIL import Image

root=Path(__file__).resolve().parents[1]
assets=root/'mod/src/main/resources/assets/minecraft_rl'
def put(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2)+'\n')
def texture(path,color,size=(16,16)):
    path.parent.mkdir(parents=True,exist_ok=True)
    image=Image.new('RGBA',size,color)
    for x in range(size[0]):
        for y in range(size[1]):
            if (x//4+y//4)%2:
                image.putpixel((x,y),tuple(max(0,c-35) for c in color[:3])+(255,))
    image.save(path)
for name,color in [('gun',(90,130,135,255)),('ammo',(226,188,76,255)),
                   ('vest',(84,132,77,255)),('regulator',(136,98,195,255))]:
    texture(assets/f'textures/item/{name}.png',color)
    put(assets/f'models/item/{name}.json',{'parent':'minecraft:item/generated',
      'textures':{'layer0':f'minecraft_rl:item/{name}'}})
texture(assets/'textures/block/turret.png',(90,122,102,255))
texture(assets/'textures/entity/actor.png',(77,163,178,255),(64,64))
put(assets/'blockstates/turret.json',{'variants':{'':{'model':'minecraft_rl:block/turret'}}})
put(assets/'models/block/turret.json',{'parent':'minecraft:block/cube_all',
 'textures':{'all':'minecraft_rl:block/turret'}})
put(assets/'models/item/turret.json',{'parent':'minecraft_rl:block/turret'})
for variant in ('baseline','training'):
    pack=root/f'assets/resourcepacks/{variant}'
    put(pack/'pack.mcmeta',{'pack':{'pack_format':34,'description':'Original RL test appearance'}})
    if variant=='training':
        for name,size in [('minecraft/textures/block/stone.png',(16,16)),
           ('minecraft_rl/textures/item/gun.png',(16,16)),
           ('minecraft_rl/textures/entity/actor.png',(64,64))]:
            texture(pack/'assets'/name,(205,73,159,255),size)
print('Original textures generated')
