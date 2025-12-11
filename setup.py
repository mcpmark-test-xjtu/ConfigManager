from setuptools import setup, find_packages

setup(
    name="configmanager",
    version="0.2.0",
    description="A simple configuration management utility library",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[],
    extras_require={
        "yaml": ["pyyaml>=6.0"],
        "toml": ["toml>=0.10.0"],
        "dev": ["pytest>=7.0.0", "black>=22.0.0", "mypy>=0.900"],
    },
)

