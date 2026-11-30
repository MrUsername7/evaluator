def browse(): #input(f'{list(i for i in dirs.keys())}\nOut of the above which set do you want to use? ')
    import os
    old_cwd = os.getcwd()
    print('Controls:'
          '\n\t<folder_name>   go to folder_name'
          '\n\t..              go to parent directory'
          '\n\tselect          select the current folder for base script actions')
    inp = ''
    base_path = os.path.join(os.getcwd(), 'tasks')
    os.chdir(base_path)
    while inp != 'select':
        print('--------------------------------------------------')
        subfolders = [f for f in os.listdir(os.getcwd()) if not os.path.isfile(os.path.join(os.getcwd(), f))]
        if subfolders:
            for i in subfolders:
                print(i)
        else:
            print('NOTE: No subdirectories from this position')
        inp = input('Input: ')
        if not (inp == '..' and os.getcwd() == base_path) and inp != 'select':
            try:
                os.chdir(os.path.join(os.getcwd(), inp))
            except FileNotFoundError:
                print('Oops! Invalid input')
    cwd = os.getcwd()
    os.chdir(old_cwd)
    return cwd.replace('\\','/')

if __name__ == '__main__':
    print(browse())
