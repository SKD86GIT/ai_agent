import os

IGNORE_DIRS = {
    'node_modules', '.git', 'dist', 'build', 'out',
    '.firebase', 'venv', '__pycache__', '.idea', '.vscode'
}

# Extensions to ignore (images, databases, etc.)
IGNORE_EXT = {'.png', '.jpg', '.jpeg', '.ico', '.sqlite', '.db', '.pyc'}

def scan_repo(root):
    files = {}
    print(f"Scanning root: {root}")
    
    for dirpath, dirnames, filenames in os.walk(root):
        # Filter directories in place
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]

        for f in filenames:
            if any(f.endswith(ext) for ext in IGNORE_EXT):
                continue

            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, root)
            
            try:
                # errors='ignore' prevents crashing on weird characters
                with open(path, 'r', encoding='utf-8', errors='ignore') as file:
                    files[rel] = file.read()
            except Exception as e:
                print(f"Skipping {rel}: {e}")
                
    return files