from time import time
from common import format_time, BaseSolution


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).readlines()
        self._solution = self._solve()

    def _solve(self):
        start_time = time()

        data = list(map(lambda a: a.strip(), self._data))

        part01 = sum([self._investigate_barcode(barcode) for barcode in data])
        part02 = self._investigate_barcode("".join(data))

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }

    def _investigate_barcode(self, barcode):
        for length in range(1, len(barcode) + 1):
            if self._substr_is_valid(length, barcode):
                return length
        return 0

    def _substr_is_valid(self, length, full):
        new = list(full[:length])
        for i in range(length, len(full), length):
            curr = full[i:i+length]
            for j in range(len(curr)):
                if new[j] != "?" and curr[j] != "?" and new[j] != curr[j]:
                    return False
                if new[j] != "?":
                    continue
                new[j] = curr[j]
        return True


solution = Solution("input/day04.txt")
print(solution)
# Part01: 7902            Part02: 1928            Duration: 18.82 ms
