import operator
import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def parse_input(path: Path):
    content = path.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    return content.split("\n")


def main1(input_):
    return reduce(operator.mul, (int(a) for a, _ in Counter(input_).most_common(3)), 1)


def main2(input_):
    counter = Counter(input_)
    return reduce(
        operator.mul,
        (int(a) for a, _ in sorted(counter.most_common(), key=lambda x: x[1])[:3]),
        1,
    )


TEST = True

TEST_FILEPATH = Path(__file__).parent / "test.input.txt"
RUN_FILEPATH = Path(__file__).parent / "input.txt"
if __name__ == "__main__":
    input_ = parse_input(TEST_FILEPATH if TEST else RUN_FILEPATH)
    print("|-----Part 1-----|\n", file=sys.stdout)
    print(main1(input_), file=sys.stdout)
    print("\n|-----Part 2-----|\n", file=sys.stdout)
    print(main2(input_), file=sys.stdout)
