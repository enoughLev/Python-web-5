import shutil
import os
from datetime import datetime


def make_reserve_arc(source, dest):
    if not os.path.exists(source) or not os.path.isdir(source):
        raise ValueError(f"Source '{source}' is not dir or not found")

    if not os.path.exists(dest):
        os.makedirs(dest)
    elif not os.path.isdir(dest):
        raise ValueError(f"Dest '{dest}' is not dir")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    source_name = os.path.basename(os.path.normpath(source))
    archive_name = f"{source_name}_{timestamp}"

    archive_path = os.path.join(dest, archive_name)

    try:
        result = shutil.make_archive(
            base_name=archive_path,
            format='zip',
            root_dir=source
        )
        print(f"Archive created: {result}")
        return result
    except Exception as e:
        raise RuntimeError(f"Error with create archive: {e}")


if __name__ == "__main__":
    try:
        archive_path = make_reserve_arc(
            source=r"C:\Users\levch\Documents\ВУЗ\ЯП\5 семестр (Python Web)\5",
            dest=r"C:\Users\levch\Documents\ВУЗ\ЯП\5 семестр (Python Web)\5"
        )
    except Exception as e:
        print(f"Error: {e}")
