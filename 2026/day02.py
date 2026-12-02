from time import time
from common import format_time, BaseSolution


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).read()
        self._solution = self._solve()

    def _solve(self):
        start_time = time()

        part01 = 0
        current = "r"
        for next_waypoint in self._data:
            part01 += self._dist(current, next_waypoint)
            current = next_waypoint

        part02 = self._data.count("r") * 6
        current = "r"
        for color in "vbgyo":
            count = self._data.count(color)
            if count != 0:
                part02 += self._dist(current, color) + (count - 1) * 6
                current = color

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }

    def _dist(self, current, next_waypoint):
        distance = "roygbv".index(next_waypoint) - "roygbv".index(current)
        distance += (distance <= 0) * 6
        return distance


solution = Solution("input/day02.txt")
print(solution)
# Part01: 3600            Part02: 5911            Duration: 172.62 µs
