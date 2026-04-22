from pathlib import Path
from send2trash import send2trash
import subprocess

desktop = Path("/Users/salehyahya/Desktop")                                        # replace dir with your pathway

for item in desktop.iterdir():
    if item.is_file():
        send2trash(str(item))

subprocess.run(["osascript", "-e", 'tell application "Finder" to empty trash'])    #this simotounly deletes the trash bin, rm line if you dont want to auto delete trash when running script
