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
        if i.endswith('.in.1'):
            convert_dir = True
            break
    if convert_dir:
        for i in range(len(v)):
            spliti = v[i].split(".")
            if spliti[-2]=='in' and spliti[-3] != 'dummy':
                try:
                    out = '{\n"in": "'
                    with open(find_real_path(f'{k}/{spliti[0]}.in.{spliti[-1]}'), 'r') as f:
                        out+=repr(f.read().strip())
                    out+='",\n"out": "'
                    with open(find_real_path(f'{k}/{spliti[0]}.out.{spliti[-1]}'), 'r') as f:
                        out += repr(f.read().strip())
                    out += '",\n"points": 0\n}'
                    with open(find_real_path(f'{k}/{spliti[-1]}.txt'), 'w') as g:
                        print(find_real_path(f'{k}/{spliti[-1]}.txt'))
                        g.write(out)
                except FileNotFoundError:
                    pass
