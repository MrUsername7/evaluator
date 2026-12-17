from pathlib import Path
from shared import *
import os, sys

dirs = tree().items()
for k, v in dirs:
    convert_dir = False
    if '1.txt' not in v or '1a.txt' not in v:
        print('1.txt' in v)
        print('1a.txt' in v)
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
                    with open(find_real_path(f'tasks/{k}/{spliti[0]}.in.{spliti[-1]}'), 'r') as f:
                        out+=repr(f.read().strip())
                    out+='",\n"out": "'
                    with open(find_real_path(f'tasks/{k}/{spliti[0]}.out.{spliti[-1]}'), 'r') as f:
                        out += repr(f.read().strip())
                    out += '",\n"points": 0\n}'
                    with open(find_real_path(f'tasks/{k}/{spliti[-1]}.txt'), 'w') as g:
                        print(find_real_path(f'tasks/{k}/{spliti[-1]}.txt'))
                        g.write(out)
                except FileNotFoundError:
                    pass
