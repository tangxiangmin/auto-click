#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auto Mouse Clicker 安装脚本
"""

from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# 读取requirements文件
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="auto-mouse-clicker",
    version="1.0.0",
    author="Auto Mouse Clicker Team",
    description="A powerful Python auto mouse clicker for macOS with multi-monitor support",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/auto-mouse-clicker",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: MacOS",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Desktop Environment",
        "Topic :: System :: Hardware",
        "Topic :: Utilities",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "auto-mouse-clicker=main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)