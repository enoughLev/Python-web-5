import os
import sys


def format_size(size):
    for unit in ['Б', 'КБ', 'МБ', 'ГБ']:
        if size < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} ТБ"


def get_dir_sizes(root_path):
    dir_sizes = {}


    def calc_size(dirpath):
        if dirpath in dir_sizes:
            return dir_sizes[dirpath]

        total = 0
        try:
            for entry in os.scandir(dirpath):
                if entry.is_file():
                    total += entry.stat().st_size
                elif entry.is_dir():
                    total += calc_size(entry.path)
        except (PermissionError, OSError):
            pass

        dir_sizes[dirpath] = total
        return total


    calc_size(root_path)
    return dir_sizes


def main():
    root_path = os.path.abspath(sys.argv[1])

    sizes = get_dir_sizes(root_path)

    subdirs = {k: v for k, v in sizes.items() if k != root_path}

    top_dirs = sorted(subdirs.items(), key=lambda x: x[1], reverse=True)[:10]

    print(f"Топ 10 самых замусоренных каталогов в {os.path.basename(root_path)}:")
    for i, (path, size) in enumerate(top_dirs, 1):
        rel_path = os.path.relpath(path, root_path)
        print(f"{i:2d}. {rel_path:<50} {format_size(size):>12}")


if __name__ == "__main__":
    main()
