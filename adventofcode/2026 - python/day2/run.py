import sys
from dataclasses import dataclass, field
from enum import Enum
from itertools import permutations
from pathlib import Path


class Waypoint(Enum):
    Red = "r"
    Orange = "o"
    Yellow = "y"
    Green = "g"
    Blue = "b"
    Violet = "v"


index_by_color = {Waypoint(w): i for i, w in enumerate("roygbv")}

N = len(Waypoint)
dist_by_pair = {}
for w1 in Waypoint:
    for w2 in Waypoint:
        v = (index_by_color[w2] - index_by_color[w1]) % N
        if v == 0:
            v = N
        dist_by_pair[(w1, w2)] = v

# print("index_by_color", index_by_color)
# print("dist_by_pair", dist_by_pair)


def parse_input(path: str):
    p = Path(path)
    content = p.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    return content.split("\n")


def main1(input_):
    pos = Waypoint.Red
    dist = 0
    for new in input_:
        w_new = Waypoint(new)
        dist += dist_by_pair[(pos, w_new)]
        pos = w_new
    return dist


# we only need to sort between color, because the same color
# is always the farthest.


def main2(input_):
    def test(order):
        key = {w.value: i for i, w in enumerate(order)}
        optimized = sorted(input_, key=lambda x: key[x])
        return main1(optimized)

    available = {Waypoint(w) for w in set(input_)} - {Waypoint.Red}
    return max(test([Waypoint.Red, *order]) for order in permutations(available))


TEST = False

TEST_FILEPATH = Path(__file__).parent / "test.input.txt"
RUN_FILEPATH = Path(__file__).parent / "input.txt"
MULTITEST = True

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
