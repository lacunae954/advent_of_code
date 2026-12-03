from time import time
from common import format_time, BaseSolution


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).readlines()
        self._solution = self._solve()

    def _solve(self):
        start_time = time()

        seen = {}
        for number in self._data:
            number = int(number.strip())
            if number not in seen:
                seen[number] = 1
            else:
                seen[number] += 1

        seen = sorted(seen.items(), key=lambda a: a[1])
        part01 = seen[-1][0] * seen[-2][0] * seen[-3][0]
        part02 = seen[0][0] * seen[1][0] * seen[2][0]

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }


solution = Solution("input/day01.txt")
print(solution)
# Part01: 165807936               Part02: 302342992               Duration: 472.55 µs
