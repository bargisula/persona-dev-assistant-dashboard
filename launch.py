#!/usr/bin/env python3
import subprocess
import sys
import os

if not os.path.exists("app.py"):
    print("Error: app.py not found")
    sys.exit(1)

if os.name == 'nt':  # Windows
    streamlit_cmd = ["venv\\Scripts\\python", "-m", "streamlit", "run", "app.py"]
else:  # Unix/Linux
    streamlit_cmd = ["venv/bin/python", "-m", "streamlit", "run", "app.py"]

try:
    subprocess.run(streamlit_cmd)
except KeyboardInterrupt:
    print("\nApplication stopped")
except Exception as e:
    print(f"Error: {e}")
