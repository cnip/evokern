import numpy as np
from typing import Optional, Tuple
from .core import PsiCalculator

class Evokern:
    """训练时注入的进化内核插件"""

    def __init__(self, lambda_psi: float = 0.01, psi_threshold: float = 1.0):
        self.lambda_psi = lambda_psi
        self.psi_threshold = psi_threshold
        self.calculator = PsiCalculator()
        self.last_psi: Optional[float] = None

    def step(self, agent) -> Tuple[float, float]:
        """
        单步更新，返回(当前Psi值, 内在进化奖励)
        调用方负责将内在奖励加到智能体的奖励信号上。
        """
        F, L = self.calculator.compute_factors(agent)
        psi = self.calculator.compute_psi(F, L)
        self.last_psi = psi

        # 奖励塑形：Ψ偏离1的程度，符号决定正负
        deviation = psi - self.psi_threshold
        intrinsic_reward = self.lambda_psi * np.sign(deviation) * abs(deviation)

        return psi, intrinsic_reward

    def needs_intervention(self) -> bool:
        """是否需要抗僵化干预（增加噪声、扩展分布等）"""
        if self.last_psi is None:
            return False
        return self.last_psi < self.psi_threshold