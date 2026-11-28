from pathlib import Path
import json, subprocess, os, sys

whitelisted_folder_names = {'Algoritmi'}

class ExitProgram(Exception):
    pass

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

def run_correct_program(filename: str) -> subprocess.CompletedProcess[str]:
    if filename.endswith('.py'):
        return subprocess.run(
            [python_windows if sys.platform=='win32' else python_linux if sys.platform=='linux' else '', file_path],
            text=True,
            input=test_file['in'].replace('\\n', '\n'),
            capture_output=True,
            timeout=timeout
        )

# hvala patrik
def find_real_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath('.')
    return os.path.join(base_path, relative_path)

print('Welcome to evaluator, inspired by HSIN!\n'
      'Currently supported:\n'
      '|----------+---------+------------------|\n'
      '| Language | Version |   Architecture   |\n'
      '|----------+---------+------------------|\n'
      '|  Python  |  3.7.3  |  Windows (x86)   |\n'
      '|  Python  |  3.7.3  |  Linux (x86-64)  |\n'
     #'| C++ (GCC) |         |                  |\n'
      '|----------+---------+------------------|\n'
      )

dirs = tree()
file_path = input('Path of the file you want to test: ').strip().strip('"').strip("'")
set_to_test = input(f'{list(i for i in dirs.keys())}\nOut of the above which set do you want to use? ')
test_files = dirs[set_to_test]
total_points = 0
timeout = 0
attempt = 0
python_windows = find_real_path('python_windows/python.exe')
python_linux = find_real_path('python_linux/bin/python3.7')
try:
    while True:
        passed_questions = []
        attempt += 1
        points = 0
        for i in range(len(test_files)):
            j = test_files[i]
            with open(find_real_path(f'{set_to_test}/{j}'),'r') as f:
                if j.endswith('.txt'):
                    if j == '.metadata.txt':
                        metadata = json.load(f)
                        total_points = metadata['total_points']
                        timeout = metadata['timeout']
                    else:
                        test_file = json.load(f)
                        test_result = run_correct_program(file_path.split()[-1])
                        program_out = test_result.stdout.strip()
                        if program_out == test_file['out']:
                            passed_questions.append([True, program_out, test_file['out']])
                            points+=test_file['points']
                        else:
                            passed_questions.append([False, program_out, test_file['out']])

        false_in_passed_questions=0
        for i in passed_questions:
            if not i[0]:
                false_in_passed_questions+=1
        print(f'\nAttempt {attempt}:\n\t{points}/{total_points} points\n\t{len(test_files)-1-false_in_passed_questions}/{len(test_files)-1} correct questions\n\t{points / total_points * 100:.2f}%')
        if false_in_passed_questions:
            print('Failed questions:')
            for i in range(len(passed_questions)):
                question=passed_questions[i]
                if not question[0]:
                    print(f'Question {i+1}:\n\tExpected: {question[2]}\n\tGot: {question[1] if question[1] else test_result.stderr.strip()}')
        else:
            raise ExitProgram('Everything was correct!')
        input('Press enter to test again...\n')
except BaseException as e:
    print(f'Exception raised: {type(e).__name__}: {e}')
    print('Thanks for trying!')
