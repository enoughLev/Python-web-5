import zipfile
import sys


def format_size(size):
    for unit in ['Б', 'КБ', 'МБ', 'ГБ']:
        if size < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} ТБ"


def print_archive_structure(archive_path):
    with zipfile.ZipFile(archive_path, 'r') as zf:
        members = zf.infolist()
        if not members:
            return

        for info in members:
            name = info.filename.rstrip('/')
            if not name:
                continue

            parts = name.split('/')
            level = len(parts) - 1
            indent = '  ' * level

            if not info.filename.endswith('/'):
                size_str = format_size(info.file_size)
                print(f"{indent}{parts[-1]} {size_str}")
            else:
                print(f"{indent}{parts[-1]}/")




if __name__ == "__main__":
    print_archive_structure(sys.argv[1])
