from setuptools import setup, find_packages

setup(
    name="rpa_demo",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["pika"],
)