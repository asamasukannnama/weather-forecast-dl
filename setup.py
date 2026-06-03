from setuptools import setup, find_packages

setup(
    name="weather-forecast-dl",
    version="0.1.0",
    author="omar-hassan-dev",
    description="Deep Learning Weather Forecasting (Pangu-Weather style)",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/omar-hassan-dev/weather-forecast-dl",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "torch>=2.0",
        "numpy>=1.24",
        "pyyaml>=6.0",
        "tqdm>=4.65",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
    ],
)
