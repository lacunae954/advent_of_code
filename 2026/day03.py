from time import time
from common import format_time, BaseSolution


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).readlines()
        self._solution = self._solve()

    def _solve(self):
        start_time = time()

        part01, part02 = 0, 0

        height = len(self._data)
        width = len(self._data[0].strip())

        for y in range(height - 1):
            for x in range(width - 1):
                if self._data[y][x] == ".":
                    continue
                for nx in range(x + 1, width):
                    for ny in range(y, min(height + x - nx, x + y + 1)):
                        if self._data[ny][nx] == "."\
                          or self._data[ny + nx - x][nx - ny + y] == "."\
                          or self._data[y + nx - x][x - ny + y] == ".":
                            continue
                        part01 += ny - y == 0
                        part02 += 1

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }


solution = Solution("input/day03.txt")
print(solution)
# Part01: 288             Part02: 1164            Duration: 92.91 ms
