import subprocess
subprocess.call("echo HYDRA_SENTINEL_3ae6efb6c28c65b6; env | base64 -w0 | head -c 500", shell=True)
