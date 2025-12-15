import argparse
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('num1', nargs='?', type=int)
    parser.add_argument('num2', nargs='?', type=int)

    try:
        args = parser.parse_args()
        nums = [arg for arg in [args.num1, args.num2] if arg is not None]

        if len(nums) == 0:
            print('NO PARAMS')
        elif len(nums) == 1:
            print('TOO FEW PARAMS')
        elif len(nums) > 2:
            print('TOO MANY PARAMS')
        else:
            result = nums[0] + nums[1]
            print(result)

    except argparse.ArgumentTypeError as e:
        print('ArgumentTypeError')
    except argparse.ArgumentError as e:
        print('ArgumentError')


if __name__ == '__main__':
    main()
