from setuptools import setup

setup(
    name="opsguard",
    version="1.0.0",
    description="OpsGuard - VPS Operations Toolkit",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="xvgncy",
    url="https://github.com/xvgncy/opsguard",
    py_modules=["opsguard"],
    python_requires=">=3.8",
    entry_points={"console_scripts": ["opsguard=opsguard:main"]},
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: System :: Systems Administration",
        "Topic :: Security",
    ],
    keywords="vps security hardening ops monitoring devops ssl dead-man-switch",
)
