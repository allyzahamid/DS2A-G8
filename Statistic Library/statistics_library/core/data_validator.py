

from abc import ABC, abstractmethod
from math import comb, exp, factorial, pi, sqrt
from statistics import mean, median, mode, stdev



class Data_Validator:
    """Validate data before statistical calculations are performed."""

    def check_empty(self, data):
        """Raise an error if the dataset is empty."""
        if data is None or len(data) == 0:
            raise ValueError("Data cannot be empty.")
        return True



    def check_invalid_values(self, data):
        """Raise an error if values are not numeric or are booleans."""
        if any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in data):
            raise TypeError("Data must contain numeric values only.")
        return True



    def validate_numeric(self, data):
        """Check that a dataset is non-empty and contains numeric values."""
        self.check_empty(data)
        self.check_invalid_values(data)
        return True



class Statistical_Method(ABC):
    """Abstract parent class shared by the statistical methods."""



    def __init__(self, data):
        """Store the dataset and validate it using Data_Validator."""
        self._data = list(data) if data is not None else []
        self.validator = Data_Validator()  # Composition: this class uses a validator object
        self.validate_data()



    def validate_data(self):
        """Validate the stored dataset."""
        return self.validator.validate_numeric(self._data)



    @abstractmethod
    def calculate(self):
        """Perform the calculation defined by the child class."""
        raise NotImplementedError



    def __len__(self):
        """Return the number of values in the dataset."""
        return len(self._data)



    def __repr__(self):
        """Return a readable representation of the object."""
        return f"{self.__class__.__name__}(data={self._data!r})"



class Descriptive_Statistics(Statistical_Method):
    """Calculate common descriptive statistics for numeric data."""



    def calculate(self):
        """Return a dictionary of descriptive-statistics results."""
        results = {
            "mean": self.mean(),
            "median": self.median(),
            "mode": self.mode(),
        }
        if len(self._data) >= 2:
            results["variance"] = self.variance()
            results["standard_deviation"] = self.standard_deviation()
        else:
            results["variance"] = None
            results["standard_deviation"] = None
        return results



    def mean(self):
        """Return the arithmetic mean."""
        return mean(self._data)



    def median(self):
        """Return the median value."""
        return median(self._data)



    def mode(self):
        """Return one most-frequent value."""
        return mode(self._data)



    def variance(self):
        """Return the sample variance (requires at least two values)."""
        if len(self._data) < 2:
            raise ValueError("Variance requires at least two data values.")
        from statistics import variance as sample_variance
        return sample_variance(self._data)



    def standard_deviation(self):
        """Return the sample standard deviation (requires at least two values)."""
        if len(self._data) < 2:
            raise ValueError("Standard deviation requires at least two data values.")
        return stdev(self._data)



class Probability_Calculations(Statistical_Method):
    """Calculate basic event probabilities from observed data."""



    def calculate(self):
        """Return the probability for each unique observed value."""
        return {value: self.basic_probability(value) for value in set(self._data)}



    def basic_probability(self, event):
        """Return the observed relative frequency of an event/value."""
        return self._data.count(event) / len(self._data)



class Inferential_Statistics(Statistical_Method):
    """Calculate basic sample-based estimates and test statistics."""



    def calculate(self):
        """Return the sample mean and approximate 95% confidence interval."""
        return {
            "sample_mean": mean(self._data),
            "confidence_interval_95": self.confidence_interval(),
        }



    def confidence_interval(self):
        """Return an approximate 95% confidence interval using 1.96."""
        if len(self._data) < 2:
            raise ValueError("Confidence interval requires at least two values.")
        sample_mean = mean(self._data)
        margin = 1.96 * stdev(self._data) / sqrt(len(self._data))
        return (sample_mean - margin, sample_mean + margin)



    def hypothesis_test(self, hypothesized_mean):
        """Return a one-sample t-statistic (not a p-value) for a hypothesized mean."""
        if len(self._data) < 2:
            raise ValueError("Hypothesis test requires at least two values.")
        sample_std = stdev(self._data)
        if sample_std == 0:
            raise ValueError("Hypothesis test is undefined when sample standard deviation is zero.")
        t_statistic = (mean(self._data) - hypothesized_mean) / (sample_std / sqrt(len(self._data)))
        return t_statistic



class Statistical_Distributions(Statistical_Method):
    """Calculate normal, binomial, and Poisson probability values."""



    def calculate(self):
        """Return normal-density and Poisson probabilities for the stored values."""
        if len(self._data) < 2:
            normal_values = None  # sample standard deviation needs two or more values
        else:
            sample_mean = mean(self._data)
            sample_std = stdev(self._data)
            normal_values = [
                self.normal_distribution(value, sample_mean, sample_std)
                for value in self._data
            ] if sample_std > 0 else None

        if any(value < 0 or not float(value).is_integer() for value in self._data):
            poisson_values = None
        else:
            poisson_values = [self.poisson_distribution(int(value)) for value in self._data]


        return {
            "normal_density_values": normal_values,
            "poisson_probability_values": poisson_values,
        }



    def normal_distribution(self, x, mu=None, sigma=None):
        """Return the normal probability density at x using mu and sigma."""
        mu = mean(self._data) if mu is None else mu
        sigma = stdev(self._data) if sigma is None and len(self._data) >= 2 else sigma
        if sigma is None or sigma <= 0:
            raise ValueError("Standard deviation must be greater than zero.")
        return (1 / (sigma * sqrt(2 * pi))) * exp(-((x - mu) ** 2) / (2 * sigma ** 2))



    def binomial_distribution(self, k, n, p):
        """Return binomial probability P(X=k), given n trials and probability p."""
        if not isinstance(k, int) or not isinstance(n, int) or n < 0 or k < 0 or k > n:
            raise ValueError("k and n must be integers with 0 <= k <= n.")
        if not 0 <= p <= 1:
            raise ValueError("p must be between 0 and 1.")
        return comb(n, k) * (p ** k) * ((1 - p) ** (n - k))



    def poisson_distribution(self, k, lam=None):
        """Return Poisson probability P(X=k), using lambda or the data mean."""
        lam = mean(self._data) if lam is None else lam
        if not isinstance(k, int) or k < 0:
            raise ValueError("k must be a non-negative integer.")
        if lam < 0:
            raise ValueError("lambda must be non-negative.")
        if lam == 0:
            return 1.0 if k == 0 else 0.0
        return (exp(-lam) * (lam ** k)) / factorial(k)
