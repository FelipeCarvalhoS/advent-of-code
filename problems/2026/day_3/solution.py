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
        self.tr = Coord(top_left.x + offset, top_left.y + rotate_by)
        self.bl = Coord(top_left.x, top_left.y + offset - rotate_by)
        self.br = Coord(top_left.x + offset - rotate_by, top_left.y + offset)

    @property
    def points(self) -> list[Coord]:
        return [self.tl, self.tr, self.bl, self.br]

    @property
    def rotations_amount(self) -> int:
        return self.width - 1

    def is_contained_in(self, matrix: list[list]):
        return all(
            (0 <= point.x < len(matrix[0])) and (0 <= point.y < len(matrix))
            for point in self.points
        )

    def walk_rotations(self):
        for i in range(self.rotations_amount):
            yield self.__class__(self.tl, self.width, i)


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
        # The solution I came up with is hilariously inneficient lol

        tree_square_count = 0

        for coord in self.walk_matrix_coords():
            width = 2
            square = Square(coord, width)

            while square.is_contained_in(self.matrix):
                for rotated_square in square.walk_rotations():
                    if self.is_tree_square(rotated_square):
                        tree_square_count += 1

                width += 1
                square = Square(coord, width)

        return tree_square_count

    def is_tree_square(self, square: Square):
        return all(self.matrix[point.x][point.y] == "#" for point in square.points)

    def walk_tree_coords(self):
        for i, row in enumerate(self.matrix):
            for j, cell in enumerate(row):
                if cell == "#":
                    yield Coord(i, j)

    def walk_matrix_coords(self):
        for i, row in enumerate(self.matrix):
            for j, _ in enumerate(row):
                yield Coord(i, j)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
