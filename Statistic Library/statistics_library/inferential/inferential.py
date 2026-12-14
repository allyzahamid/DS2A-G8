from statistics_library.core.stats_method import Stats_Method
import math


class Inferential(Stats_Method):
    """Performs basic inferential statistical calculations."""

    def calculate(self):
        return {"Mean": self.mean(), "Confidence Interval": self.conf_int()}

    def mean(self):
        return sum(self._data) / len(self._data)

    def conf_int(self, confidence=0.95):
        if len(self._data) < 2:
            raise ValueError("At least two values are required.")

        z_values = {0.90: 1.645, 0.95: 1.960, 0.99: 2.576}

        if confidence not in z_values:
            raise ValueError("Use 0.90, 0.95, or 0.99 confidence.")

        average = self.mean()

        variance = sum((value - average) ** 2 for value in self._data) / (len(self._data) - 1)

        std_err = math.sqrt(variance) / math.sqrt(len(self._data))
        margin = z_values[confidence] * std_err

        return (average - margin, average + margin)

    def h_test(self, pop_mean, alpha=0.05):
        if len(self._data) < 2:
            raise ValueError("At least two values are required.")

        if not isinstance(pop_mean, (int, float)) or isinstance(pop_mean, bool):
            raise ValueError("Population mean must be numeric.")

        if not 0 < alpha < 1:
            raise ValueError("Alpha must be between 0 and 1.")

        average = self.mean()

        variance = sum(
            (value - average) ** 2 for value in self._data
        ) / (len(self._data) - 1)

        std_dev = math.sqrt(variance)

        if std_dev == 0:
            raise ValueError("Standard deviation cannot be zero.")

        z_score = (
            average - pop_mean
        ) / (std_dev / math.sqrt(len(self._data)))

        p_value = math.erfc(abs(z_score) / math.sqrt(2))

        return {"Z-Score": z_score, "P-Value": p_value,"Alpha": alpha, "Decision": ("Reject the null hypothesis"
       
        if p_value < alpha
        else "Fail to reject the null hypothesis")}
