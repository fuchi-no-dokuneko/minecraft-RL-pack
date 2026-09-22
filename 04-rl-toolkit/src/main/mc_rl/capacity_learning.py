import time
import numpy as np


def qualifies(config,model):
    return config['model']=='none' or bool(model and model.get('training_updates',0)>0
        and model.get('replay_entries',0)>0 and np.isfinite(model.get('last_loss',float('nan'))))


class Learner:
    def __init__(self,env,config):
        from stable_baselines3 import DQN
        from stable_baselines3.common.logger import configure
        from .tagged_buffers import TaggedReplayBuffer
        from .image_features import policy_kwargs
        self.model=DQN('CnnPolicy' if config['observation']=='rgb' else 'MlpPolicy',env,
            buffer_size=config['buffer_size'],learning_starts=1000,batch_size=64,learning_rate=.0003,
            target_update_interval=1000,seed=config['seed'],device='cpu',
            replay_buffer_class=TaggedReplayBuffer,policy_kwargs=policy_kwargs(config))
        self.model.set_logger(configure(format_strings=[]));self.loss=None

    def encode(self,observation):
        return observation if observation.shape==self.model.observation_space.shape else observation.transpose(2,0,1)

    def add(self,before,obs,action,reward,terminated,truncated,info):
        m=self.model;started=time.perf_counter()
        detail=dict(info,**{'TimeLimit.truncated':bool(truncated and not terminated)})
        m.replay_buffer.add(self.encode(before)[None],self.encode(obs)[None],np.asarray([action]),
            np.asarray([reward]),np.asarray([terminated or truncated]),[detail])
        replay=(time.perf_counter()-started)*1000;started=time.perf_counter()
        m.num_timesteps+=1;m._on_step()
        if m.num_timesteps>m.learning_starts and m.num_timesteps%4==0:
            m.train(gradient_steps=1,batch_size=64);self.loss=float(m.logger.name_to_value['train/loss'])
            if not np.isfinite(self.loss):raise RuntimeError('Nonfinite capacity learner loss')
        return dict(replay_ms=replay,learning_ms=(time.perf_counter()-started)*1000)

    def summary(self):
        m=self.model;b=m.replay_buffer
        arrays=sum(v.nbytes for v in vars(b).values() if isinstance(v,np.ndarray))
        tensor_bytes=lambda values:sum(v.numel()*v.element_size() for v in values)
        optimizer=[v for state in m.policy.optimizer.state.values() for v in state.values() if hasattr(v,'numel')]
        return dict(model='DQN',policy=type(m.policy).__name__,device='cpu',training_updates=m._n_updates,last_loss=self.loss,
            replay_entries=b.size(),replay_capacity=b.buffer_size,replay_array_bytes=arrays,
            parameter_bytes=tensor_bytes(m.policy.parameters()),optimizer_bytes=tensor_bytes(optimizer),
            observation_shape=m.observation_space.shape,encoder=type(m.q_net.features_extractor).__name__)
