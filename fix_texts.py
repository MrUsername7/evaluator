from pathlib import Path
from shared import *
import os, sys

dirs = tree().items()
for k, v in dirs:
    convert_dir = False
    for i in v:
        if i.endswith('.txt'):
            convert_dir = True
            break
    if convert_dir:
        for i in v:
            path = find_real_path(f'tasks/{k}/{i}')
            with open(path, 'r') as f:
                file = f.read()
            if "'" in file:
                with open(path, 'w') as f:
                    print(path)
                    f.write(file.replace("'",''))
