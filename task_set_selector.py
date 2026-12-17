def browse(): #input(f'{list(i for i in dirs.keys())}\nOut of the above which set do you want to use? ')
    import os
    old_cwd = os.getcwd()
    print('Controls:'
          '\n\t<folder_number>   go to folder under folder_number'
          '\n\t..                go to parent directory'
          '\n\tWhen there are no subdirectories, the browser will automatically select the folder.')#select          select the current folder for base script actions')
    inp = ''
    base_path = os.path.join(os.getcwd(), 'tasks')
    os.chdir(base_path)
    while True:
        print('--------------------------------------------------')
        subfolders = [f for f in os.listdir(os.getcwd()) if not os.path.isfile(os.path.join(os.getcwd(), f))]
        if subfolders:
            for i in range(len(subfolders)):
                print(f'{i+1}: {subfolders[i]}')
        else:
            break
        inp = input('Input: ')
        if not '.' in inp:
            inp = int(inp)
        if not (inp == '..' and os.getcwd() == base_path):
            try:
                os.chdir(os.path.join(os.getcwd(), subfolders[int(inp)-1] if isinstance(inp, int) else inp))
            except FileNotFoundError:
                print('Oops! Invalid input')
    cwd = os.getcwd()
    os.chdir(old_cwd)
    return cwd.replace('\\','/')
