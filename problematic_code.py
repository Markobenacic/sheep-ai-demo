#!/usr/bin/env python
import urllib.request
import os
import sys

# This domain no longer exists → attacker could take it over
DIST_URL = "http://python-distribute.org/distribute_setup.py"

def download_distribute():
    print("Downloading Distribute...")
    data = urllib.request.urlopen(DIST_URL).read()   # ❌ Dangerous external fetch
    with open("distribute_setup.py", "wb") as f:
        f.write(data)

    print("Running distribute_setup.py")
    os.system(f"{sys.executable} distribute_setup.py")   # ❌ Executes whatever was downloaded

if __name__ == "__main__":
    download_distribute()
