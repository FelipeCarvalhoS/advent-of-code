import argparse
from collections import Counter
import re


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

        self.order = "roygbv"
        self.positions = {color: n for n, color in enumerate(self.order)}

    def part1(self):
        path = "r" + self.file
        pairs = tuple(zip(path[:-1], path[1:]))

        sum_distance = 0

        for curr, dest in pairs:
            curr_pos = self.positions[curr]
            dest_pos = self.positions[dest]

            distance = (dest_pos - curr_pos - 1) % len(self.order) + 1

            sum_distance += distance

        return sum_distance

    def part2(self):
        optimal_order = "rvbgyo"

        def get_uses_per_color():
            uses_per_color = Counter(self.file)

            for color in self.order:
                uses_per_color.setdefault(color, 0)

            return uses_per_color

        uses_per_color = get_uses_per_color()
        curr_color = "r"
        sum_distance = 0

        for next_color in optimal_order:
            if uses_per_color[next_color] == 0:
                continue

            curr_pos = self.positions[curr_color]
            dest_pos = self.positions[next_color]
            distance = (dest_pos - curr_pos - 1) % len(self.order) + 1

            sum_distance += distance
            uses_per_color[next_color] -= 1

            sum_distance += uses_per_color[next_color] * len(self.order)

            curr_color = next_color

        return sum_distance


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
