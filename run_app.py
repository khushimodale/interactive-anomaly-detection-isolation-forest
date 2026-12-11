import subprocess
import sys
import os

folder = os.path.dirname(os.path.abspath(__file__))

python_path = sys.executable.replace(
    "pythonw.exe", "python.exe"
)

app_path = os.path.join(folder, "app.py")

subprocess.Popen(
    [python_path, app_path],
    cwd=folder
)
