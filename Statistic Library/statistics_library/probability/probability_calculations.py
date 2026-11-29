from ..core.statistical_method import StatisticalMethod

class ProbabilityCalculations(StatisticalMethod):
    """Perform basic probability calculations."""

    def calculate(self, data):
        """Calculate the probability from favorable and total outcomes."""
        if not isinstance(data, (list, tuple)) or len(data) != 2:
            raise ValueError("Provide [favorable, total].")

        return self.calculate_probability(data[0], data[1])

    def calculate_probability(self, favorable, total):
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

    def calculate_complement(self, probability):
        """Calculate the complement of a probability."""
        if not 0 <= probability <= 1:
            raise ValueError("Probability must be between 0 and 1.")
       
        return 1 - probability