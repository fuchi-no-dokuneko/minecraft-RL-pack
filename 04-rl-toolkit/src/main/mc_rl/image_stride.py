"""Optional DQN image policy; external observations remain full-size uint8."""
from torch import nn
from stable_baselines3.common.torch_layers import BaseFeaturesExtractor
from stable_baselines3.dqn.policies import DQNPolicy,QNetwork


class StridedRGB(BaseFeaturesExtractor):
    def __init__(self,observation_space):
        assert observation_space.shape==(3,256,256)
        super().__init__(observation_space,features_dim=256)
        self.layers=nn.Sequential(nn.Conv2d(3,8,3,stride=2),nn.ReLU(),
            nn.Conv2d(8,16,3,stride=2),nn.ReLU(),nn.AdaptiveAvgPool2d(4),nn.Flatten())

    def forward(self,observations):return self.layers(observations)


class StrideQNetwork(QNetwork):
    def extract_features(self,obs,features_extractor):
        # Slice byte observations before allocating normalized float batches.
        reduced=obs[:,:,::4,::4].float()
        if self.normalize_images:reduced=reduced/255.0
        return features_extractor(reduced)


class StridePolicy(DQNPolicy):
    def make_q_net(self):
        arguments=self._update_features_extractor(self.net_args,features_extractor=None)
        return StrideQNetwork(**arguments).to(self.device)
