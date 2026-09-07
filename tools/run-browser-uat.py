"""Run browser UAT after preparing the real server's test materials."""
import subprocess
from lab.process_state import stop
from lab.manager import start

stop('api');print(start('api'),flush=True)
subprocess.run(['./run-python','tools/browser-uat-setup.py'],check=True)
subprocess.run(['node','client-browser/uat.mjs'],check=True)
