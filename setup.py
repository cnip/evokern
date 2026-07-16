from setuptools import setup, find_packages

setup(
    name="evokern",
    version="0.1.0",
    description="AI进化内核 — 基于Ψ指数的智能体抗僵化插件",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Evokern Team",
    url="https://github.com/your-username/evokern",
    packages=find_packages(),
    install_requires=[
        "numpy",
    ],
    extras_require={
        "rl": ["gymnasium", "stable-baselines3"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)