import numpy as np
from typing import Dict, Tuple

class PsiCalculator:
    """Ψ指数计算器 — 测量智能体的演化潜力"""

    @staticmethod
    def compute_factors(agent) -> Tuple[Dict[str, float], Dict[str, float]]:
        """
        从智能体中提取6个F因子和5个L因子，返回连续值(0~1)。
        此为模拟实现，实际使用需根据具体agent结构重写。
        """
        # 模拟提取 —— 真实环境中需替换为对agent内部状态的测量
        F = {
            "F1_结构多中心性": np.random.uniform(0, 1),
            "F2_异质信息流": np.random.uniform(0, 1),
            "F3_制度化容错": np.random.uniform(0, 1),
            "F4_核心可争议性": np.random.uniform(0, 1),
            "F5_冗余资源池": np.random.uniform(0, 1),
            "F6_理论技术反馈环": np.random.uniform(0, 1),
        }
        L = {
            "L1_单一权力垄断": np.random.uniform(0, 1),
            "L2_信息边界闭合": np.random.uniform(0, 1),
            "L3_思想罪惩罚": np.random.uniform(0, 1),
            "L4_角色遗传固化": np.random.uniform(0, 1),
            "L5_绝对效率审判": np.random.uniform(0, 1),
        }
        return F, L

    @staticmethod
    def compute_psi(F: Dict[str, float], L: Dict[str, float]) -> float:
        """计算连续Ψ值，分母+1防止零除"""
        sum_f = np.sum(list(F.values()))
        sum_l = np.sum(list(L.values()))
        psi = sum_f / (sum_l + 1.0)
        return psi

    @staticmethod
    def needs_intervention(psi: float, threshold: float = 1.0) -> bool:
        """判断是否需要抗僵化干预"""
        return psi < threshold