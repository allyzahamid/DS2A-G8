from statistics_library.core.stats_method import Stats_Method
from collections import Counter
import math

class Descriptive(Stats_Method):
    """Calculates basic descriptive statistics."""

    def calculate(self):
        return {"Mean": self.mean(), "Median": self.median(), "Mode": self.mode(),
            "Variance": self.variance(), "Standard Deviation": self.std_dev()}

    def mean(self):
        return sum(self._data) / len(self._data)

    def median(self):
        values = sorted(self._data)
        size = len(values)
        middle = size // 2

        if size % 2 == 0:
            return (values[middle - 1] + values[middle]) / 2

        return values[middle]

    def mode(self):
        counts = Counter(self._data)
        highest = max(counts.values())

        return [
            value for value, count in counts.items()
            if count == highest]

    def variance(self):
        average = self.mean()

        return sum((value - average) ** 2 for value in self._data) / len(self._data)

    def std_dev(self):
        return math.sqrt(self.variance())

    def sort_data(self, order="ascending"):
        if order == "ascending":
            return sorted(self._data)

        if order == "descending":
            return sorted(self._data, reverse=True)

        raise ValueError("Order must be ascending or descending.")
