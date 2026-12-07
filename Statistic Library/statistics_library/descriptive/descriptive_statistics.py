from statistics import mean, median, mode, variance, stdev
from ..core.statistical_method import StatisticalMethod
from ..core.data_validator import DataValidator

class DescriptiveStatistics(StatisticalMethod):
    """Perform descriptive statistical calculations."""

    def __init__(self):
        """Initialize the descriptive statistics class."""
        super().__init__()
        self.__validator = DataValidator()

    def calculate(self, data):
        """Calculate the mean of the given data."""
        return self.calculate_mean(data)

    def mean(self, data):
        """Calculate the mean."""
        self.__validator.validate_data(data)
        return mean(data)

    def median(self, data):
        """Calculate the median."""
        self.__validator.validate_data(data)
        return median(data)

    def sort(self, data, order="asc"):
        """Return the data sorted from lowest to highest ("asc") or highest to lowest ("desc")."""
        self.__validator.validate_data(data)
        self.__check_order(order)
        return sorted(data, reverse=(order == "desc"))

    def mode(self, data):
        """Calculate the mode."""
        self.__validator.validate_data(data)
        return mode(data)

    def range(self, data):
        """Calculate the range."""
        self.__validator.validate_data(data)
        return max(data) - min(data)

    def variance(self, data):
        """Calculate the sample variance."""
        self.__validator.validate_data(data)

        if len(data) < 2:
            raise ValueError("At least two values are required.")

        return variance(data)

    def standard_deviation(self, data):
        """Calculate the sample standard deviation."""
        self.__validator.validate_data(data)

        if len(data) < 2:
            raise ValueError("At least two values are required.")

        return stdev(data)

 def __check_order(self, order):
        """Check that order is "asc" or "desc"."""
        if order not in ("asc", "desc"):
            raise ValueError('Order must be "asc" or "desc".')
