import sys
from pathlib import Path


def parse_input(path: str):
    p = Path(path)
    content = p.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    return [[c == "#" for c in line] for line in content.split("\n")]


def is_square(grid, x: int, y: int, a: int):
    return (
        grid[x][y]
        and grid[x + a - 1][y]
        and grid[x][y + a - 1]
        and grid[x + a - 1][y + a - 1]
    )


def main1(grid):
    X = len(grid)
    Y = len(grid[0])
    return sum(
        is_square(grid, x, y, a + 1)
        for x in range(X - 1)
        for y in range(Y - 1)
        for a in range(1, min([X - x, Y - y]))
    )


def is_square_2(grid, x: int, y: int, a: int, rot: int):
    try:
        return int(
            grid[x][y + rot]
            and grid[x + a - 1 - rot][y]
            and grid[x + rot][y + a - 1]
            and grid[x + a - 1][y + a - 1 - rot]
        )
    except IndexError:
        return 0


def main2(grid):
    X = len(grid)
    Y = len(grid[0])
    return sum(
        is_square_2(grid, x, y, a + 1, rot)
        for x in range(X - 1)
        for y in range(Y - 1)
        for a in range(1, min([X - x, Y - y]))
        for rot in range(0, a)
    )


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
