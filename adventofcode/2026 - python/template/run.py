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
if __name__ == "__main__":
    input_ = parse_input(TEST_FILEPATH if TEST else RUN_FILEPATH)
    print(f"|-----Part 1-----|\n\n {main1(input_)}", file=sys.stdout)
    print(f"\n|-----Part 2-----|\n\n {main1(input_)}", file=sys.stdout)
