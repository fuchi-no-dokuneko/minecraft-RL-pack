import json,time,os
from pathlib import Path
from gymnasium.utils.env_checker import check_env
from pettingzoo.test import parallel_api_test
from lab.gym_env import SingleActorEnv
from lab.parallel_env import MinecraftEnv

instance=os.environ.get('RL_TEST_INSTANCE','b')
start=time.perf_counter();gym=SingleActorEnv(instance,reset_mode='cold')
check_env(gym,skip_render_check=True);gym.close()
parallel=MinecraftEnv(instance,max_cycles=20,reset_mode='cold')
parallel_api_test(parallel,num_cycles=20);parallel.close()
result={'gymnasium':True,'pettingzoo_parallel':True,'instance':instance,
 'reset_mode':'cold','seconds':time.perf_counter()-start}
Path('evidence/training/env-checkers-cold.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
