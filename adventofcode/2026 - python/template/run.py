import sys
from pathlib import Path


def parse_input(path: str):
    p = Path(path)
    content = p.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    return content.split("\n")


def main1(input_):
    return 0


def main2(input_):
    return 0


TEST = True

TEST_FILEPATH = Path(__file__).parent / "test.input.txt"
RUN_FILEPATH = Path(__file__).parent / "input.txt"
MULTITEST = False

if __name__ == "__main__":
    input_ = parse_input(TEST_FILEPATH if TEST else RUN_FILEPATH)
    print("|-----Part 1-----|\n", file=sys.stdout)
    if TEST and MULTITEST:
        for i, line in enumerate(input_):
            print(f"Test #{i + 1}", file=sys.stdout)
            print(main1(line), file=sys.stdout)
    else:
        print(main1(input_[0] if MULTITEST else input_), file=sys.stdout)
    print("\n|-----Part 2-----|\n", file=sys.stdout)
    if TEST and MULTITEST:
        for i, line in enumerate(input_):
            print(f"Test #{i + 1}", file=sys.stdout)
            print(main2(line), file=sys.stdout)
    else:
        print(main2(input_[0] if MULTITEST else input_), file=sys.stdout)
