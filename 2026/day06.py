from time import time
from common import format_time, BaseSolution
from math import sqrt


class Solution(BaseSolution):
    def __init__(self, input_file):
        self._data = open(input_file).readlines()
        self._solution = self._solve()

    def _solve(self):
        # this solution is slow but really funny because i solved part 2
        # with a graphing calculator before implementing it with code

        start_time = time()

        data = list(map(lambda a: a.strip(), self._data))

        self._abs_functions = [
            lambda d, x0, y0, x1: d + x0 + y0 - x1,
            lambda d, x0, y0, x1: d - x0 + y0 + x1,
            lambda d, x0, y0, x1: -d - x0 + y0 + x1,
            lambda d, x0, y0, x1: -d + x0 + y0 - x1
        ]

        self._known_coordinates = {
            "1": (47, 30),
            "2": (29, 59),
            "3": (56, 35)
        }

        self._nodes = {}

        for line in data:
            node, connections = line.split("-")
            connections = connections.split(",")
            for connection in connections:
                if node not in self._nodes:
                    self._nodes[node] = []
                if connection not in self._nodes:
                    self._nodes[connection] = []
                self._nodes[connection].append(node)
                self._nodes[node].append(connection)

        self._nodes = dict(sorted(self._nodes.items(), key=lambda a: len(a[1])))
        self._target_distance = sqrt(len(self._nodes)) - 1

        candidates = set()
        for i, corner_node in enumerate(self._nodes.keys()):
            if len(candidates) == 1:
                break
            part01 = str(self._part01_solve(corner_node, candidates, i))[2:-2]

        corner_candidates = self._get_corner_candidates()

        correct_corner_coordinates = {}
        for i, corner_node in enumerate(corner_candidates):
            correct_corner_coordinates[corner_node] = self._get_correct_corner_coordinate(corner_node, corner_candidates, i)

        candidates = []
        for i, node in enumerate(correct_corner_coordinates):
            coordinate = correct_corner_coordinates[node]
            distance = self._distance_between(node, "2026")
            candidates.append(self._get_points_at_distance(coordinate, distance))

        part02 = candidates[0].intersection(candidates[1], candidates[2], candidates[3])
        part02 = str(part02)[2:-2].replace(" ", "")

        stop_time = time()

        return {
            "part01": part01,
            "part02": part02,
            "duration": format_time(stop_time - start_time)
        }

    def _part01_solve(self, start_node, candidates=None, i=0):
        queue_dist = [(start_node, 0)]
        queue = [start_node]
        visited = []
        distances = []
        while len(queue) != 0:
            node, distance = queue_dist.pop(0)
            if i == 0 and distance == self._target_distance:
                candidates.add(node)
            elif i != 0 and distance != self._target_distance and node in candidates:
                candidates.remove(node)
            queue.pop(0)
            connections = self._nodes[node]
            visited.append(node)
            distances.append((node, distance))
            for connection in connections:
                if connection in visited or connection in queue:
                    continue
                queue_dist.append((connection, distance + 1))
                queue.append(connection)
        return candidates

    def _distance_between(self, start_node, end_node):
        queue_dist = [(start_node, 0)]
        queue = [start_node]
        visited = []
        distances = []
        while len(queue) != 0:
            node, distance = queue_dist.pop(0)
            if node == end_node:
                return distance
            queue.pop(0)
            connections = self._nodes[node]
            visited.append(node)
            distances.append((node, distance))
            for connection in connections:
                if connection in visited or connection in queue:
                    continue
                queue_dist.append((connection, distance + 1))
                queue.append(connection)

    def _get_points_at_distance(self, coordinate, distance):
        points = set()
        x0, y0 = coordinate
        for i in range(4):
            y_sign = 1 if i < 2 else -1
            x_sign = 1 if i % 2 == 0 else -1
            x = x0
            y = y0 + y_sign
            while y_sign * y > y_sign * y0:
                y = self._abs_functions[i](distance, x0, y0, x)
                points.add((x, y))
                x += x_sign
        return points

    def _get_corner_candidates(self):
        corner_coordinates = {}
        for i, corner_node in enumerate(self._nodes.keys()):
            if i == 4:
                break
            candidates = []
            for node, coordinate in self._known_coordinates.items():
                distance = self._distance_between(node, corner_node)
                candidates.append(self._get_points_at_distance(coordinate, distance))
            corner_coordinates[corner_node] = candidates[0].intersection(candidates[1], candidates[2])
        return corner_coordinates

    def _get_correct_corner_coordinate(self, corner_node, corner_coordinates, i):
        candidates = corner_coordinates[corner_node]
        for candidate in candidates:
            distances = 0
            for j in range(1, 4):
                other_candidates = list(corner_coordinates.values())[(i + j) % 4]
                prev_distance = 0
                for other_candidate in other_candidates:
                    distance = abs(candidate[0] - other_candidate[0]) + abs(candidate[1] - other_candidate[1])
                    if (distance == self._target_distance and prev_distance == self._target_distance):
                        return candidate
                    prev_distance = distance


solution = Solution("input/day06.txt")
print(solution)
# Part01: 1461            Part02: 34,39           Duration: 933.54 ms
