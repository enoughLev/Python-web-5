import sys


def main():
    args = sys.argv[1:]

    sort_flag = '--sort' in args
    if sort_flag:
        args = [a for a in args if a != '--sort']

    key_value_pairs = {}
    for arg in args:
        if '=' in arg:
            key, value = arg.split('=', 1)
            key_value_pairs[key] = value

    if sort_flag:
        sorted_pairs = sorted(key_value_pairs.items())
    else:
        sorted_pairs = key_value_pairs.items()

    for key, value in sorted_pairs:
        print(f"Key: {key}, Value: {value}")


if __name__ == "__main__":
    main()
