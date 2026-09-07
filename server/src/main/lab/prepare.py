import shutil
from .paths import ROOT, RUNTIME, PORTS, CONFIG

def prepare(name,refresh_mod=True):
    run = RUNTIME/name
    run.mkdir(parents=True, exist_ok=True)
    if name=='api':
        return run
    (run/'mods').mkdir(exist_ok=True)
    cache=ROOT/'mod/.local-tool-app/launcher-cache'
    (run/'.fabric').mkdir(exist_ok=True)
    for link,target in [(run/'libraries',cache/'libraries'),
                        (run/'.fabric/server',cache/'.fabric/server')]:
        if target.exists() and not link.exists():link.symlink_to(target)
    builds = sorted((ROOT/'mod/build/libs').glob('minecraft-rl-*.jar'))
    jars = [x for x in builds if not x.name.endswith(('-dev.jar','-sources.jar'))]
    if not jars:
        raise FileNotFoundError('Build mod first')
    if refresh_mod or not (run/'mods/minecraft-rl.jar').exists():
        shutil.copy2(jars[-1], run/'mods/minecraft-rl.jar')
    shutil.copy2(ROOT/'mod/.local-tool-app/fabric-api.jar', run/'mods/fabric-api.jar')
    worldedit=ROOT/'mod/.local-tool-app/worldedit.jar'
    if worldedit.exists():shutil.copy2(worldedit,run/'mods/worldedit.jar')
    (run/'eula.txt').write_text('eula=true\n')
    values = {'server-ip':'0.0.0.0', 'server-port':PORTS['instance_'+name]['port'],
      'online-mode':'false', 'enforce-secure-profile':'false','white-list':'false',
      'level-type':'minecraft:flat','level-seed':CONFIG['world_seed'],
      'generate-structures':'false','spawn-protection':0,'max-tick-time':-1,
      'view-distance':CONFIG['view_distance'],'simulation-distance':CONFIG['simulation_distance'],
      'enable-rcon':'false','enable-query':'false', 'gamemode':'survival',
      'sync-chunk-writes':'true','max-players':4,'motd':'Minecraft RL Laboratory'}
    (run/'server.properties').write_text(''.join(f'{k}={v}\n' for k,v in values.items()))
    return run
