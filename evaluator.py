from pathlib import Path
from shared import *
import json, subprocess, os, sys, task_set_selector

class ExitProgram(Exception):
    pass

def run_correct_program(filename: str):
    try:
        if filename.endswith('.py'):
            return subprocess.run(
                [python_windows if sys.platform=='win32' else python_linux if sys.platform=='linux' else '', file_path],
                text=True,
                input=test_file['in'].replace('\\n', '\n'),
                capture_output=True,
                timeout=timeout
            )
    except subprocess.TimeoutExpired:
        pass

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
set_to_test = task_set_selector.browse()
test_files = dirs[set_to_test]
total_points = 0
timeout = 0
attempt = 0
python_windows = find_real_path('python_windows/python.exe')
print(python_windows)
python_linux = find_real_path('python_linux/bin/python3.7')
try:
    while True:
        passed_questions = []
        attempt += 1
        points = 0
        foreign = 0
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
                        test_id=j.split('.')[0]
                        test_result = run_correct_program(file_path.split()[-1])
                        if test_result:
                            program_out = test_result.stdout.strip()
                            program_err = test_result.stderr.strip()
                            if program_out == test_file['out']:
                                passed_questions.append([True, program_out, test_file['out'], program_err, test_id])
                                points+=test_file['points']
                            else:
                                passed_questions.append([False, program_out, test_file['out'], program_err, test_id])
                        else:
                            passed_questions.append([False, '', test_file['out'], 'Time Limit Exceeded', test_id])
                else:
                    foreign+=1
        false_in_passed_questions=0
        for i in passed_questions:
            if not i[0]:
                false_in_passed_questions+=1
        print(f'\nAttempt {attempt}:\n\t{points}/{total_points} points\n\t{len(test_files)-1-false_in_passed_questions-foreign}/{len(test_files)-1-foreign} correct questions\n\t{points / total_points * 100:.2f}%')
        if false_in_passed_questions:
            print('Failed questions:')
            for i in passed_questions:
                if not i[0]:
                    print(f'Question {i[4]}:\n\tExpected: {repr(i[2]).replace("'",'')}\n\tGot: {repr(i[1] if i[1] else i[3]).replace("'",'')}')
        else:
            raise ExitProgram('Everything was correct!')
        input('Press enter to test again...\n')
#finally:
except BaseException as e:
    print(f'Exception raised: {type(e).__name__}: {e}')
    print('Thanks for trying!')
