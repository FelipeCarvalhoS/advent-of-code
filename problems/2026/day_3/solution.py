import argparse
from dataclasses import dataclass
import re


@dataclass
class Coord:
    x: int
    y: int


class Square:
    tl: Coord
    tr: Coord
    bl: Coord
    br: Coord
    width: int

    def __init__(self, top_left: Coord, width: int, rotate_by=0):
        offset = width - 1

        self.width = width
        self.tl = Coord(top_left.x + rotate_by, top_left.y)
        self.tr = Coord(self.tl.x + offset, self.tl.y + rotate_by)
        self.bl = Coord(self.tl.x - rotate_by, self.tl.y + offset)
        self.br = Coord(self.tl.x + offset - rotate_by, self.tl.y + offset)

    @property
    def points(self) -> list[Coord]:
        return [self.tl, self.tr, self.bl, self.br]

    @property
    def amount_rotations(self) -> int:
        return self.width - 2

    def is_contained_in(self, matrix: list[list]):
        return all(
            (0 <= point.x < len(matrix[0])) and (0 <= point.y < len(matrix))
            for point in self.points
        )

    def walk_rotations(self):
        yield self

        for i in range(self.amount_rotations):
            pass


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

            while square.is_contained_in(self.matrix):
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
                    yield Coord(i, j)

    def is_tree_square(self, square: Square):
        return all(point == "#" for point in square.points)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
