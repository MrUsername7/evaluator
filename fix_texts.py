from pathlib import Path
import os, sys

whitelisted_folder_names = {'Algoritmi'}

def tree(start="."):
    start = Path(start).resolve()
    directory_tree = {}
    for i in start.rglob("*"):
        if i.is_dir():
            # Find the first whitelisted folder in the path
            idx = next((k for k, part in enumerate(i.parts) if part in whitelisted_folder_names), None)
            if idx is not None:
                items = list(i.iterdir())
                if items and all(f.is_file() for f in items):
                    rel_key = Path(*i.parts[idx:]).as_posix()
                    directory_tree[rel_key] = sorted(f.name for f in items)
    return directory_tree

# hvala patrik
def find_real_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath('.')
    return os.path.join(base_path, relative_path)

dirs = tree().items()
for k, v in dirs:
    convert_dir = False
    for i in v:
        if i.endswith('.txt'):
            convert_dir = True
            break
    if convert_dir:
        for i in v:
            path = find_real_path(f'{k}/{i}')
            with open(path, 'r') as f:
                file = f.read()
            if "'" in file:
                with open(path, 'w') as f:
                    print(path)
                    f.write(file.replace("'",''))
