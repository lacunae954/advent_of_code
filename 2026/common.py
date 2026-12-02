class BaseSolution():
    def __str__(self):
        return "Part01: {}\t\tPart02: {}\t\tDuration: {}".format(
            self._solution["part01"],
            self._solution["part02"],
            self._solution["duration"]
        )


def format_time(time):
    if time > 5:
        return "{} s".format(round(time, 2))
    if time > 0.005:
        return "{} ms".format(round(time * 1_000, 2))
    return "{} µs".format(round(time * 1_000_000, 2))
