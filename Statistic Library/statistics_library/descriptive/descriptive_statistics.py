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

    def calculate_mean(self, data):
        """Calculate the mean."""
        self.__validator.validate_data(data)
        return mean(data)

    def calculate_median(self, data):
        """Calculate the median."""
        self.__validator.validate_data(data)
        return median(data)

    def calculate_mode(self, data):
        """Calculate the mode."""
        self.__validator.validate_data(data)
        return mode(data)

    def calculate_range(self, data):
        """Calculate the range."""
        self.__validator.validate_data(data)
        return max(data) - min(data)

    def calculate_variance(self, data):
        """Calculate the sample variance."""
        self.__validator.validate_data(data)

        if len(data) < 2:
            raise ValueError("At least two values are required.")

        return variance(data)

    def calculate_standard_deviation(self, data):
        """Calculate the sample standard deviation."""
        self.__validator.validate_data(data)

        if len(data) < 2:
            raise ValueError("At least two values are required.")

        return stdev(data)