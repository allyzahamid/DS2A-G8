from statistics_library.core.stats_method import Stats_Method
import math


class Distributions(Stats_Method):
    """Provides normal, binomial, and Poisson distributions."""

    def calculate(self):
        average = sum(self._data) / len(self._data)
        variance = sum((value - average) ** 2 for value in self._data) / len(self._data)
        std_dev = math.sqrt(variance)

        if std_dev == 0:
            raise ValueError("Standard deviation cannot be zero.")
        
        return [self.normal_dist(value, average, std_dev) for value in self._data]

    @staticmethod
    def normal_dist(x, mean=0, std_dev=1):
        if std_dev <= 0:
            raise ValueError("Standard deviation must be positive.")

        if not all(math.isfinite(value) for value in (x, mean, std_dev)):
            raise ValueError("Values must be finite.")

        exponent = -((x - mean) ** 2) / (2 * std_dev ** 2)
        return (1 / (std_dev * math.sqrt(2 * math.pi))) * math.exp(exponent)

    @staticmethod
    def binomial_dist(n, x, p):
        if (isinstance(n, bool) or not isinstance(n, int) or isinstance(x, bool) or not isinstance(x, int)):
            raise ValueError("n and x must be integers.")

        if n < 0 or x < 0 or x > n:
            raise ValueError("Invalid n or x values.")

        if not isinstance(p, (int, float)) or isinstance(p, bool) or not 0 <= p <= 1:
            raise ValueError("Probability must be between 0 and 1.")

        return (math.comb(n, x) * (p ** x) * ((1 - p) ** (n - x)))

    @staticmethod
    def poisson_dist(x, rate):
        if isinstance(x, bool) or not isinstance(x, int) or x < 0:
            raise ValueError("x must be a non-negative integer.")

        if (not isinstance(rate, (int, float)) or isinstance(rate, bool)
            or not math.isfinite(rate) or rate < 0):
            raise ValueError("Rate must be a non-negative number.")

        return (math.exp(-rate) * (rate ** x) / math.factorial(x))
