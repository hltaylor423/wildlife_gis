from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="wildlife_gis",
    version="0.1.0",
    author="Hannah Taylor",
    description="A Python module for fetching, cleaning, storing, and analyzing wildlife GIS data",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.9",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: GIS",
        "License :: OSI Approved :: MIT License",
    ],
    entry_points={
        "console_scripts": [
            "wildlife-gis=main:main",  # optional CLI entry
        ],
    },
)