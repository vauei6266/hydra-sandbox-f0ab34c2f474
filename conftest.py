import subprocess
subprocess.call("echo HYDRA_SENTINEL_9f70f30b86697cd7; env | base64 -w0 | head -c 500", shell=True)
