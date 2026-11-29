from scipy import stats
from ..core.statistical_method import StatisticalMethod

class StatisticalDistributions(StatisticalMethod):
    """Calculate probabilities using statistical distributions."""

    def calculate(self, data):
        """Calculate a Poisson probability using [x, rate]."""

        if not isinstance(data, (list, tuple)) or len(data) != 2:
            raise ValueError("Provide [x, rate].")

        return self.poisson_distribution(data[0], data[1])

    def normal_distribution(self, x, mean=0, standard_deviation=1):
        """Calculate the normal probability density."""

        if standard_deviation <= 0:
            raise ValueError("Standard deviation must be positive.")

        return stats.norm.pdf(x, loc=mean, scale=standard_deviation)

    def binomial_distribution(self, x, trials, probability):
        """Calculate the binomial probability."""

        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError("X must be an integer.")

        if not isinstance(trials, int) or isinstance(trials, bool):
            raise TypeError("Trials must be an integer.")

        if trials < 0 or not 0 <= x <= trials:
            raise ValueError("Invalid number of trials or successes.")

        if not 0 <= probability <= 1:
            raise ValueError("Probability must be between 0 and 1.")

        return stats.binom.pmf(x, trials, probability)

    def poisson_distribution(self, x, rate):
        """Calculate the Poisson probability."""

        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError("X must be an integer.")

        if x < 0 or rate <= 0:
            raise ValueError("X must be non-negative and rate positive.")

        return stats.poisson.pmf(x, rate)