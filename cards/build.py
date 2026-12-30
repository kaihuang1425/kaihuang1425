"""python build.py : rebuild every card into ../assets"""
import subprocess, sys, pathlib
here = pathlib.Path(__file__).parent
jobs = [subprocess.Popen([sys.executable, here / f'{n}.py']) for n in ('trialmatch', 'keystone', 'ciuk', 'opencampus', 'exitus', 'aura', 'ladder')]
sys.exit(max(j.wait() for j in jobs))
