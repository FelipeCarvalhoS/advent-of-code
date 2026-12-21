import argparse
from dataclasses import dataclass
import re


@dataclass
class Coords:
    x: int
    y: int


class Square:
    def __init__(
        self,
        top_left: Coords,
        width: int,
    ):
        self.width = width
        self.tl = top_left
        self.tr = Coords(self.tl.x + self.width, self.tl.y)
        self.bl = Coords(self.tl.x, self.tl.y + self.width)
        self.br = Coords(self.tl.x + self.width, self.tl.y + self.width)

    def is_contained_by(self, matrix: list[list]) -> bool:
        return self.br.y < len(matrix) and self.br.x < len(matrix[0])


class Solution:
    filename_real_input = "real_input.txt"
    filename_test_input = "test_input.txt"

    @staticmethod
    def get_nums(string: str) -> list[int]:
        return list(map(int, re.findall(r"[-+]?\d+", string)))

    def __init__(self, test=False):
        self.filename = self.filename_test_input if test else self.filename_real_input
        self.file = open(self.filename, "r").read()
        self.lines = self.file.splitlines()

    def get_tree_coords(self) -> Coords:
        pass

    def part1(self):
        print(self.file)

    def part2(self):
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
