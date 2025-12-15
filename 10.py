import argparse

def format_text_block(frame_height, frame_width, file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            content = f.read()

        lines = content.splitlines(keepends=False)

        formatted_lines = []
        for line in lines:
            if not line:
                formatted_lines.append('')
                continue

            while len(line) > frame_width:
                formatted_lines.append(line[:frame_width])
                line = line[frame_width:]

            formatted_lines.append(line)

        result = formatted_lines[:frame_height]

        while len(result) < frame_height:
            result.append('')

        return '\n'.join(line.ljust(frame_width) for line in result)

    except FileNotFoundError as e:
        return f"FileNotFoundError: {e}"
    except PermissionError as e:
        return f"PermissionError: {e}"
    except UnicodeDecodeError as e:
        return f"UnicodeDecodeError: {e}"
    except Exception as e:
        return f"{type(e).__name__}: {e}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--frame-height', type=int, required=True)
    parser.add_argument('--frame-width', type=int, required=True)
    parser.add_argument('file_name', help='Имя файла')

    args = parser.parse_args()

    result = format_text_block(args.frame_height, args.frame_width, args.file_name)
    print(result)


if __name__ == '__main__':
    main()
