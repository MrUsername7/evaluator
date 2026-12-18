from shared import *

dirs = tree().items()
for k, v in dirs:
    convert_dir = False
    if '1.txt' not in v or '1a.txt' not in v:
        for i in v:
            if i.endswith('.in.1') or i.endswith('.in.1a'):
                convert_dir = True
                break
    if convert_dir:
        with open(f'{k}/.metadata.txt', 'w') as f:
            print(f'{k}/.metadata.txt')
            f.write('{\n"total_points": 0,\n"timeout": 1\n}')
        for i in range(len(v)):
            spliti = v[i].split(".")
            if spliti[-2]=='in' and spliti[-3] != 'dummy':
                try:
                    out = '{\n"in": "'
                    with open(f'{k}/{spliti[0]}.in.{spliti[-1]}', 'r') as f:
                        out+=repr(f.read().strip()).replace("'",'')
                    out+='",\n"out": "'
                    with open(f'{k}/{spliti[0]}.out.{spliti[-1]}', 'r') as f:
                        out += repr(f.read().strip()).replace("'",'')
                    out += '",\n"points": 0\n}'
                    with open(f'{k}/{spliti[-1]}.txt', 'w') as g:
                        print(f'{k}/{spliti[-1]}.txt')
                        g.write(out)
                except FileNotFoundError:
                    pass
