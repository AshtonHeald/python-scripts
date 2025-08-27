from pathlib import Path
import argparse

file_extensions = {
    'IMAGES': ['jpg', 'png', 'gif', 'jpeg', 'webp', 'svg', 'ico', 'glb'],
    'FONTS': ['woff', 'ttf', 'woff2', 'otf'],
    'AUDIO': ['mp3', 'wav'],
    'VIDEOS': ['mp4', 'avi', 'mkv', 'webm'],
    'DOCS': ['doc', 'docx', 'gdoc', 'txt', 'md'],
    'PDF': ['pdf'],
    'EXEC': ['exe', 'msi', 'bash', 'bat', 'bin', 'cmd', 'sys', 'dll', 'com', 'sh'],
    'ARCHIVES': ['zip', 'tar', 'rar', '7z', 'gz', 'bz2', 'xz'],
    'DATABASES': ['db', 'sql', 'csv', 'json'],
    'CODE': ['py', 'js', 'html', 'css', 'jsx', 'tsx', 'ts', 'xml', 'svelte', 'vue', 'jsx', 'php'],
}

def organize_files(directory):
    path = Path(directory).expanduser()

    def move(file, folder):
        folder_path = path / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        file.replace(folder_path / file.name)

    for file in path.iterdir():
        if file.is_file():
            file_ext = file.suffix[1:].lower()
            for key, extensions in file_extensions.items():
                if file_ext in extensions:
                    move(file, key)
                    break
            else:
                move(file, 'LANDFILL')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Organize files in a directory by type")
    parser.add_argument(
        "directory",
        nargs="?",
        default="~/Downloads",
        help="Directory to organize (default: ~/Downloads)"
    )
    args = parser.parse_args()

    organize_files(args.directory)