import argparse
import re


class Barcode:
    pattern: list[str]
    characters: list[str]

    def __init__(self, line: str):
        self.pattern = list(line)
        self.characters = self._get_characters()
        self.min_instructions = len(self.characters)
        self.max_instructions = len(self.pattern)

    def discover_instructions(self):
        if self.min_instructions == 0:
            return choice("roygbv")
        elif self.min_instructions == 1:
            return self.characters[0]

        for i in range(self.min_instructions, self.max_instructions):
            for ordering in self._walk_possible_orderings(i):
                print(self.characters, i)
                print(ordering)

    def _walk_possible_orderings(self, n_instructions: int):
        instructions = self.pattern[:n_instructions]
        unknown_indexes = [i for i in enumerate(instructions) if i]

    def _test_instructions(self, instructions: list[str]):
        pass

    def _get_characters(self):
        characters = set(self.pattern)
        characters.discard("?")
        return list(characters)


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

    def part1(self):
        for line in self.lines:
            barcode = Barcode(line)
            barcode.discover_instructions()
            print("-----")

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
