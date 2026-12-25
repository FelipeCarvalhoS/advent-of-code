import argparse
from itertools import batched, product
from random import choice
import re
from typing import Generator

# My solution is rather overengineered because you don't actually need to discover
# a valid set of instructions for the barcodes but I love how I did it anyway xD


class MergeConflictException(Exception):
    pass


class Barcode:
    def __init__(self, line: str):
        self.pattern = list(line)
        self.characters = self._get_characters()
        self.min_instructions = len(self.characters)
        self.max_instructions = len(self.pattern)

        self.discovered_instructions = self._discover_instructions()
        self.discovered_instructions_len = len(self.discovered_instructions)

    def _discover_instructions(self) -> str:
        if self.min_instructions == 0:
            return choice("roygbv")
        elif self.min_instructions == 1:
            return self.characters[0]

        for i in range(self.min_instructions, self.max_instructions + 1):
            initial_instructions = self._merge_batches(i)

            if initial_instructions is None:
                continue

            no_unknown_instructions = all(
                instruction != "?" for instruction in initial_instructions
            )

            if no_unknown_instructions:
                return initial_instructions

            for possibility in self._walk_possibilities(initial_instructions):
                if self._test_possibility(possibility):
                    return possibility

        raise ValueError("Every barcode must have a solution set of instructions")

    def _test_possibility(self, possibility: str) -> bool:
        batches = list(batched((self.pattern), len(possibility)))

        for batch in batches:
            for i, instruction in enumerate(batch):
                if instruction == "?":
                    continue

                if instruction != possibility[i]:
                    return False

        return True

    def _walk_possibilities(self, initial_instructions: str) -> Generator[str]:
        unknown_spots_indexes = [
            i
            for i, instruction in enumerate(initial_instructions)
            if instruction == "?"
        ]

        for fillers in product(self.characters, repeat=len(unknown_spots_indexes)):
            yield self._fill_unknown_with(initial_instructions, fillers)

    def _fill_unknown_with(
        self, initial_instructions: str, fillers: tuple[str, ...]
    ) -> str:
        initial_instructions_list = list(initial_instructions)

        for filler in fillers:
            unknown_index = initial_instructions_list.index("?")
            initial_instructions_list[unknown_index] = filler

        return "".join(initial_instructions_list)

    def _merge_batches(self, n_instructions: int) -> str | None:
        batches = list(batched((self.pattern), n_instructions))
        merged = []

        for i in range(n_instructions):
            try:
                instruction = self._get_instruction_for_merge(batches, i)
                merged.append(instruction)
            except MergeConflictException:
                return None

        return "".join(merged)

    def _get_instruction_for_merge(
        self, batches: list[tuple[str, ...]], index: int
    ) -> str:
        candidates = set(
            batch[index]
            for batch in batches
            if index < len(batch) and batch[index] != "?"
        )

        if len(candidates) == 0:
            return "?"

        if len(candidates) == 1:
            return next(iter(candidates))

        raise MergeConflictException

    def _get_characters(self) -> list[str]:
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
        barcodes = [Barcode(line) for line in self.lines]
        return sum(barcode.discovered_instructions_len for barcode in barcodes)

    def part2(self):
        giant_code = "".join(self.lines)
        giant_barcode = Barcode(giant_code)
        return giant_barcode.discovered_instructions_len


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
