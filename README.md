# Clean Desktop
A macOS Quick Action that removes loose files from your Desktop homepage in one click, with optional automatic Trash deletion.
---


## IMPORTANT

### Finder / Automation Permissions
- or this tool to work correctly, macOS must allow execution through Finder.
- You must enable your IDE Finder permissions, this will be asked of you the first time you run script
- If not configured properly, the script may run but perform no actions.
---


## Overview
This tool integrates with Finder via Automator and runs a Python script when you select Right-click → Quick Actions → Clean Desktop.

When triggered:
- Deletes only loose files on the Desktop  
- Does not touch folders  
- Does not delete anything inside folders  
- Sends files to Trash  
- Can optionally empty Trash (see Optional section)
---

## Features
- 1 click cleanup via right-click → Quick Actions → Clean Desktop.
- Preserves all folders  
- Removes Desktop clutter instantly  
- Uses Trash by default (recoverable)  
- Native macOS Quick Action integration  
---

## How It Works
- Right click Desktop  
- Select: Quick Actions → Clean Desktop  
- Script executes in the background  
- Loose files are moved to Trash (or automatically deletes trash bin)  
---


## How to Install

### 1. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependency
```bash
pip install send2trash
```

### 3. Update Desktop Path
Inside `main.py`, replace:
```python
Path("/Users/your_username/Desktop")
```

with your actual path:
```bash
echo ~/Desktop
```

Example:
```python
Path("/Users/salehyahya/Desktop")
```

### 4. Create Automator Quick Action
- Open Automator  
- Select: Quick Action  
- Set:
  ```
  Workflow receives: files or folders in Finder
  ```

- Add: Run Shell Script  
- Use your Python path:
```bash
which python3
```

Example:
```bash
/opt/homebrew/bin/python3 /Users/your_username/DesktopCleaner/src/main.py
```

### 5. Save
Name:
```
Clean Desktop
```

## Project Structure
```
DesktopCleaner/
├── src/
│   └── main.py
├── LICENSE
├── README.md
├── requirements.txt
├── .gitignore
```
---

## Optional: Automatic Trash Deletion
If you dont want the loose files to simootounaly be deleted from your trash bin then remove the following from src/main.py
```
subprocess.run(["osascript", "-e", 'tell application "Finder" to empty trash'])
```
---

## License
MIT License