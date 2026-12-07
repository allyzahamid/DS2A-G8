from ..core.statistical_method import StatisticalMethod

class ProbabilityCalculations(StatisticalMethod):
    """Perform basic probability calculations."""

    def calculate(self, data):
        """Calculate the probability from favorable and total outcomes."""
        if not isinstance(data, (list, tuple)) or len(data) != 2:
            raise ValueError("Provide [favorable, total].")

        return self.probability(data[0], data[1])

    def probability(self, favorable, total):
        """Calculate the probability of an event."""

        if isinstance(total, bool) or not isinstance(total, (int, float)):
            raise TypeError("Total must be numeric.")
       
        if isinstance(favorable, bool) or not isinstance(favorable, (int, float)):
            raise TypeError("Favorable outcomes must be numeric.")
       
        if total <= 0:
            raise ValueError("Total must be greater than zero.")
       
        if favorable < 0 or favorable > total:
            raise ValueError("Invalid favorable outcomes.")

        return favorable / total

    def complement(self, probability):
        """Calculate the complement of a probability."""
        if not 0 <= probability <= 1:
            raise ValueError("Probability must be between 0 and 1.")
       
        return 1 - probability

def joint_probability(self, probability1, probability2):
        """Return the probability of two independent events both happening (p1 * p2)."""
        self.__check_probability(probability1)
        self.__check_probability(probability2)

        return probability1 * probability2

    def joint_complement(self, probability1, probability2):
        """Return the probability that two independent events do NOT both happen (1 - p1 * p2)."""
        return 1 - self.joint_probability(probability1, probability2)

    def __check_probability(self, value):
        """Check that a value is a number from 0 to 1."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Probability must be numeric.")

        if not 0 <= value <= 1:
            raise ValueError("Probability must be between 0 and 1.")
