from torch import nn
from stable_baselines3.common.torch_layers import BaseFeaturesExtractor
from .image_stride import StridePolicy,StridedRGB


class CompactRGB(BaseFeaturesExtractor):
    """Learned strided features from the full 256x256 RGB observation."""
    def __init__(self,observation_space):
        assert observation_space.shape==(3,256,256)
        super().__init__(observation_space,features_dim=256)
        self.layers=nn.Sequential(nn.Conv2d(3,8,5,stride=4),nn.ReLU(),
            nn.Conv2d(8,16,3,stride=4),nn.ReLU(),nn.AdaptiveAvgPool2d(4),nn.Flatten())

    def forward(self,observations):return self.layers(observations)


class PooledRGB(BaseFeaturesExtractor):
    """Pool full RGB observations before the learned spatial feature layers."""
    def __init__(self,observation_space):
        assert observation_space.shape==(3,256,256)
        super().__init__(observation_space,features_dim=256)
        self.layers=nn.Sequential(nn.AvgPool2d(4),nn.Conv2d(3,8,3,stride=2),nn.ReLU(),
            nn.Conv2d(8,16,3,stride=2),nn.ReLU(),nn.AdaptiveAvgPool2d(4),nn.Flatten())

    def forward(self,observations):return self.layers(observations)


def policy_kwargs(config):
    options=dict(net_arch=[64,64])
    kinds=dict(compact=CompactRGB,pooled=PooledRGB,strided=StridedRGB)
    encoder=kinds.get(config.get('rgb_encoder','compact'))
    if config['observation']=='rgb' and encoder:
        options['features_extractor_class']=encoder
    return options


def policy_type(config):
    if config['observation']!='rgb':return 'MlpPolicy'
    return StridePolicy if config.get('rgb_encoder')=='strided' else 'CnnPolicy'
