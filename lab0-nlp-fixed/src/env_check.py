import sys, json, platform, os
import sklearn, numpy as np

os.makedirs("logs", exist_ok=True)
os.makedirs("results", exist_ok=True)

log_text = f"Python: {sys.version}\nPlatform: {platform.platform()}\nsklearn: {sklearn.__version__}\nnumpy: {np.__version__}\n"

with open("logs/lab0_run.log","w",encoding="utf-8") as f:
    f.write(log_text)

env = {"python":sys.version,"sklearn":sklearn.__version__,"numpy":np.__version__}
with open("results/lab0_env.json","w") as f:
    json.dump(env,f,indent=2)

print("Env check done")
