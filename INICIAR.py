import os
import subprocess

if not os.path.exists('.venv'):
    subprocess.run('install.bat')

subprocess.run('run_server.bat')
