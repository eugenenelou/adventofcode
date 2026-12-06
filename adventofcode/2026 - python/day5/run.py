import re
import sys
from abc import abstractmethod
from dataclasses import dataclass
from pathlib import Path


def to_int(l: list[int]) -> int:
    return int("".join(str(x) for x in l))


def to_digits(i: int) -> list[int]:
    return [int(c) for c in str(i)]


def to_oct(i: int) -> list[int]:
    return [int(c) for c in oct(i)[2:]]


@dataclass
class Button:
    type: str

    @abstractmethod
    def apply(self, value: list[int]): ...


@dataclass
class BkspButton(Button):
    def apply(self, value: list[int]):
        value.pop()
        if value:
            return value
        return [0]


@dataclass
class OctButton(Button):
    def apply(self, value: list[int]):
        return to_oct(to_int(value))


@dataclass
class DigitButton(Button):
    digit: int

    def apply(self, value: list[int]):
        value.append(self.digit)
        return value


@dataclass
class StarDigitButton(Button):
    digit: int

    def apply(self, value: list[int]):
        return to_digits(self.digit * to_int(value))


@dataclass
class DivideDigitButton(Button):
    digit: int

    def apply(self, value: list[int]):
        return to_digits(to_int(value) // self.digit)


@dataclass
class MapDigitButton(Button):
    digit_a: int
    digit_b: int

    def apply(self, value: list[int]):
        return [self.digit_b if d == self.digit_a else d for d in value]


def parse_input(path: str):
    p = Path(path)
    content = p.read_text()
    if content.endswith("\n"):
        content = content[:-1]
    res = []
    for button in content[1:-1].split("] ["):
        match button:
            case "oct":
                res.append(OctButton(type=button))
            case "bksp":
                res.append(BkspButton(type=button))
            case _d if re.match(r"^\d+$", button):
                res.append(DigitButton(type="digit", digit=int(button)))
            case _s if re.match(r"^\*\d+$", button):
                res.append(StarDigitButton(type="digit", digit=int(button[1:])))
            case _d if re.match(r"^/\d+$", button):
                res.append(DivideDigitButton(type="digit", digit=int(button[1:])))
            case _d if re.match(r"^\d->\d$", button):
                a, b = button.split("->")
                res.append(MapDigitButton(type="digit", digit_a=int(a), digit_b=int(b)))
            case _:
                raise ValueError(button)
    return res


def toto(button_1, button_2, button_3):
    print(f"{button_1=}, {button_2=}, {button_3=}")
    return 0


def main1(buttons):
    return sum(
        {
            to_int(button_1.apply(button_2.apply(button_3.apply([0]))))
            for button_1 in buttons
            for button_2 in buttons
            for button_3 in buttons
        }
    )


def main2(buttons):
    seen = {0}
    new = {0}
    while new:
        next_new = set()
        for new_number in new:
            for button in buttons:
                digits = button.apply(to_digits(new_number))
                if len(digits) > 4:
                    continue
                next_number = to_int(digits)
                if next_number not in seen:
                    next_new.add(next_number)
                    seen.add(next_number)
        new = next_new
    return sum(seen)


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
