from time import time
from common import format_time, BaseSolution
import sys


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).read()
        self._solution = self._solve()

    def _solve(self):
        start_time = time()
        # lol
        sys.setrecursionlimit(10000)

        self._instructions = {
            "append": lambda a: a[0] * 10 + a[1],
            "multiply": lambda a: a[0] * a[1],
            "divide": lambda a: int(a[0] / a[1]),
            "replace": lambda a: int(str(a[0]).replace(str(a[1]), str(a[2]))),
            "oct": lambda a: int(oct(a[0])[2:]),
            "bksp": lambda a: int(a[0] / 10)
        }

        our_instructions = {
            "append": [],
            "multiply": [],
            "divide": [],
            "replace": [],
            "oct": [[0]],
            "bksp": [[0]]
        }

        for instruction in self._data.split(" "):
            if instruction == "[bksp]":
                continue
            if instruction == "[oct]":
                continue
            if "->" in instruction:
                target = int(instruction[1])
                value = int(instruction[-2])
                our_instructions["replace"].append([target, value])
                continue
            if "/" in instruction:
                value = int(instruction[-2])
                our_instructions["divide"].append([value])
                continue
            if "*" in instruction:
                value = int(instruction[-2])
                our_instructions["multiply"].append([value])
                continue
            value = int(instruction[1])
            our_instructions["append"].append([value])

        self._our_instructions = our_instructions

        part01 = sum(self._recurse(0, 0, set(), False))
        part02 = sum(self._recurse(0, 0, set(), True))

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }

    def _recurse(self, current_number, depth, seen, unrestricted):
        if not unrestricted and depth == 3:
            return current_number

        for instruction, alternatives in self._our_instructions.items():
            for alternative in alternatives:
                args = [current_number] + alternative
                new = self._instructions[instruction](args)
                if unrestricted and (new > 9999 or new in seen):
                    continue
                if unrestricted:
                    seen.add(new)
                new = self._recurse(new, depth + 1, seen, unrestricted)
                if new not in seen:
                    seen.add(new)

        if depth == 0:
            return seen
        return 0


solution = Solution("input/day05.txt")
print(solution)
# Part01: 23815           Part02: 38437889                Duration: 35.72 ms
