import sys
from pathlib import Path


def parse_input(path: str):
    p = Path(path)
    content = p.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    return content.split("\n")


def can_work(target: str, n: int):
    N = len(target)
    for i in range(n):
        char = None
        for c in range(i, N, n):
            match (target[c], char):
                case "?", _:
                    continue
                case x, None:
                    char = x
                case x, y if x != y:
                    return False
    return True


def main1(input_):
    res = 0
    for line in input_:
        i = 1
        while not can_work(line, i):
            i += 1
        res += i
    return res


def main2(input_):
    return main1(["".join(input_)])


TEST = False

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
