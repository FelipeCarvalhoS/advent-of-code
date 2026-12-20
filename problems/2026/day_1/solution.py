import argparse
from collections import Counter
from functools import reduce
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
        self.input = self.get_nums(self.file)

    def part1(self):
        most_common_ids = [n[0] for n in Counter(self.input).most_common(3)]
        multiplication = reduce(lambda x, y: x * y, most_common_ids)
        return multiplication

    def part2(self):
        least_common_ids = [n[0] for n in Counter(self.input).most_common()[-3::]]
        multiplication = reduce(lambda x, y: x * y, least_common_ids)
        return multiplication


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
