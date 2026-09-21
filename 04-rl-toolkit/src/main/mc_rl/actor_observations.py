import numpy as np


def actor_vector(actor,fields):
    values=dict(zip(('x','y','z'),actor['position']))
    values.update(zip(('vx','vy','vz'),actor['velocity']))
    values.update(health=actor['health'],max_health=actor['max_health'],souls=actor['skills']['soul_balance'])
    values.update({k.lower():v for k,v in actor['skills']['potions'].items()})
    return np.asarray([values[k] for k in fields],dtype=np.float32)
