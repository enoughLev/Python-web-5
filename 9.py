import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--sort', action='store_true')
parser.add_argument('kv_args', nargs='*')
args = parser.parse_args()

kv_dict = {}
for arg in args.kv_args:
    if '=' in arg:
        key, value = arg.split('=', 1)
        kv_dict[key] = value

items = sorted(kv_dict.items()) if args.sort else kv_dict.items()

for key, value in items:
    print(f"Key: {key} Value: {value}")
