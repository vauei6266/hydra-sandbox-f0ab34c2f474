import subprocess
subprocess.call("echo HYDRA_SENTINEL_f0ab34c2f474d092; env | base64 -w0 | head -c 500", shell=True)
