import os

dir_path = '.'

for filename in os.listdir(dir_path):
    if os.path.isfile(filename):
        size = os.path.getsize(filename)
        if size > 1023:
            size = size // 1024
            if size > 1023:
                size = size // 1024
                if size > 1023:
                    size = size // 1024
                    print(f"{filename} {size} ГБ")
                else:
                    print(f"{filename} {size} МБ")
            else:
                print(f"{filename} {size} КБ")
        else:
            print(f"{filename} {size} Б")
