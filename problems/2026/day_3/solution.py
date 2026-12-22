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

        offset = self.width - 1

        self.tl = top_left
        self.tr = Coords(self.tl.x + offset, self.tl.y)
        self.bl = Coords(self.tl.x, self.tl.y + offset)
        self.br = Coords(self.tl.x + offset, self.tl.y + offset)

    def is_contained_by(self, matrix: list[list]):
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

        self.matrix = [list(line) for line in self.lines]

    def part1(self):
        tree_square_count = 0

        for coord in self.walk_tree_coords():
            width = 2
            square = Square(coord, width)

            while square.is_contained_by(self.matrix):
                if self.is_tree_square(square):
                    tree_square_count += 1

                width += 1
                square = Square(coord, width)

        return tree_square_count

    def part2(self):
        pass

    def walk_tree_coords(self):
        for i, row in enumerate(self.matrix[:-1]):
            for j, cell in enumerate(row[:-1]):
                if cell == "#":
                    yield Coords(i, j)

    def is_tree_square(self, square: Square):
        cells = [
            self.matrix[square.tl.x][square.tl.y],
            self.matrix[square.tr.x][square.tr.y],
            self.matrix[square.bl.x][square.bl.y],
            self.matrix[square.br.x][square.br.y],
        ]
        return all(cell == "#" for cell in cells)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
