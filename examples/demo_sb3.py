"""
示例：将Evokern接入Stable-Baselines3 PPO训练
注意：此为模拟演示，真实环境需适配agent内部因子提取。
"""
import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from evokern import Evokern

class EvokernCallback(BaseCallback):
    def __init__(self, evo: Evokern, verbose=0):
        super().__init__(verbose)
        self.evo = evo

    def _on_step(self) -> bool:
        # 这里仅演示调用，不修改训练奖励（因SB3训练已封装）
        # 实际完整集成需重写rollout收集或使用自定义环境
        psi, reward = self.evo.step(self.model)
        if self.evo.needs_intervention():
            # 无法直接干预SB3内部，但可触发外部行为或记录日志
            print(f"警告: Ψ值 {psi:.2f} 低于阈值，建议干预")
        return True

# 创建环境
env = gym.make("CartPole-v1")
model = PPO("MlpPolicy", env, verbose=1)

# 创建Evokern实例
evo = Evokern(lambda_psi=0.01, psi_threshold=1.0)
callback = EvokernCallback(evo)

# 训练（演示用，仅少量步数）
model.learn(total_timesteps=1000, callback=callback)
env.close()
print("演示完成。")