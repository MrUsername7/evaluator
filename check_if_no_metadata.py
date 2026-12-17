from pathlib import Path
from shared import tree
import json, subprocess, os, sys, task_set_selector

whitelisted_folder_names = {'tasks'}

dirs = tree()
for k, v in dirs.items():
    if '.metadata.txt' not in v:
        print(k)
