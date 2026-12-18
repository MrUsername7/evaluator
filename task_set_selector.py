from shared import *
import tempfile, urllib.request, zipfile

def download_and_extract_zip(url: str, dest: str | Path = ".", timeout: float = 60.0) -> Path:
    if "://" not in url:
        url = f"http://{url}"

    dest_path = Path(dest).resolve()
    dest_path.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        archive_path = Path(tmpdir) / "archive.zip"

        with urllib.request.urlopen(url, timeout=timeout) as resp, open(archive_path, "wb") as out:
            while chunk := resp.read(65536):
                out.write(chunk)

        with zipfile.ZipFile(archive_path) as zf:
            for member in zf.infolist():
                target = (dest_path / member.filename).resolve()
                if not target.is_relative_to(dest_path):
                    raise ValueError(f"Blocked path traversal in zip member: {member.filename}")
            zf.extractall(dest_path)

    return dest_path

def browse():
    import os
    old_cwd = os.getcwd()
    print('Controls:'
          '\n\t<folder_number>   go to folder under folder_number'
          '\n\t..                go to parent directory'
          '\n\tWhen there are no subdirectories, the browser will automatically select the folder.')
    base_tree = tree(os.getcwd())
    base_path = os.path.join(os.getcwd(), 'tasks')
    os.chdir(base_path)
    while True:
        print('--------------------------------------------------')
        if base_tree.get(os.getcwd().replace('\\','/')) == ['.download.txt']:
            with open('.download.txt', 'r') as f:
                print('Downloading data, please wait...')
                download_and_extract_zip(f.read().strip(), os.getcwd())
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

if __name__ == '__main__':
    print(browse())
