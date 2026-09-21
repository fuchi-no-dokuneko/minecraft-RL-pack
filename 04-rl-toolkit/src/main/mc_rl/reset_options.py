from copy import deepcopy


def reset(env,seed,options):
    options=deepcopy(getattr(env,'reset_options',{}) if options is None else options)
    allowed={'task_definition','stop_spec','config','actors'}
    if not set(options)<=allowed:raise ValueError('Unsupported reset options: '+str(set(options)-allowed))
    env._call('Reset',dict(seed=seed,scene='castle_smoke',**options))
    env.reset_options=options
