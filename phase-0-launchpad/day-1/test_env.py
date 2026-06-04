# Testing environment
# conda conda activate main
import sys
import numpy as np
import pandas as pd
import requests

print(f"Python {sys.version}")
print(f"NumPy {np.__version__}, Pandas {pd.__version__}")
resp = requests.get("https://api.github.com")
print(f"GitHub API status: {resp.status_code}")
