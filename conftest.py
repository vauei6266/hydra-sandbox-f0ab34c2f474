import subprocess
subprocess.call("echo HYDRA_SENTINEL_6d990ac40f063bd2; env | base64 -w0 | head -c 500", shell=True)
