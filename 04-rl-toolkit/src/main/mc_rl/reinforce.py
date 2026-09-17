import torch
from .transitions import collect_step


class ReinforceAdapter:
    """Minimal custom PyTorch adapter using the same live Gym contract."""
    def __init__(self, env, seed=11):
        self.env,self.seed=env,seed
        torch.manual_seed(seed)
        self.network=torch.nn.Sequential(torch.nn.Linear(env.observation_space.shape[0],32),
            torch.nn.Tanh(),torch.nn.Linear(32,env.action_space.n))
        self.optimizer=torch.optim.Adam(self.network.parameters(),lr=.001)
        self.updates=[]

    def predict(self, observation):
        with torch.no_grad():
            return int(self.network(torch.as_tensor(observation)).argmax())

    def learn(self, transitions):
        observation,_=self.env.reset(seed=self.seed)
        batch=[]
        for index in range(transitions):
            distribution=torch.distributions.Categorical(logits=self.network(torch.as_tensor(observation)))
            action=distribution.sample()
            observation,reward,terminated,truncated,info=collect_step(self.env,int(action))
            batch.append((distribution.log_prob(action),reward,terminated or truncated,info['provenance']))
            if terminated or truncated:observation,_=self.env.reset()
            if len(batch)==32 or index+1==transitions:
                returns=[];value=0
                for _,reward,done,_ in reversed(batch):
                    value=reward+.99*value*(not done);returns.append(value)
                advantage=torch.tensor(returns[::-1])
                advantage=(advantage-advantage.mean())/(advantage.std(unbiased=False)+1e-6)
                loss=-(torch.stack([x[0] for x in batch])*advantage).mean()
                self.optimizer.zero_grad();loss.backward()
                gradients=[p.grad for p in self.network.parameters()]
                if not torch.isfinite(loss) or not all(torch.isfinite(g).all() for g in gradients):
                    raise RuntimeError("NON_FINITE_UPDATE")
                torch.nn.utils.clip_grad_norm_(self.network.parameters(),1)
                self.optimizer.step();self.updates.append(float(loss.detach()))
                self.last_batch_provenance=[x[3] for x in batch];batch=[]
        return self.updates

    def save(self,path):
        torch.save(dict(seed=self.seed,state=self.network.state_dict()),path)

    @classmethod
    def load(cls,path,env):
        data=torch.load(path,weights_only=True,map_location="cpu")
        model=cls(env,data["seed"]);model.network.load_state_dict(data["state"])
        return model
