from setuptools import setup, find_packages

setup(
    name="rpa_demo",
    version="0.1.1",
    packages=find_packages(),
    install_requires=["pika"],
)