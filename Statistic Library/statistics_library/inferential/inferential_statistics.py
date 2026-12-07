from collections import namedtuple
from ..core.statistical_method import StatisticalMethod
from ..core.data_validator import DataValidator
from ..core import _math

TTestResult = namedtuple("TTestResult", ["statistic", "pvalue", "df"])

class InferentialStatistics(StatisticalMethod):
    """Perform inferential statistical calculations."""

    def __init__(self):
        """Initialize the inferential statistics class."""
        super().__init__()
        self.__validator = DataValidator()

    def calculate(self, data):
        """Calculate the confidence interval of the given data."""
        
        return self.calculate_confidence_interval(data)

    def confidence_interval(self, data, confidence=0.95):
        """Calculate the confidence interval."""
        self.__validator.validate_data(data)

        if len(data) < 2:
            raise ValueError("At least two values are required.")

        if not 0 < confidence < 1:
            raise ValueError("Confidence must be between 0 and 1.")

        return stats.t.interval(
            confidence,
            df=len(data) - 1,
            loc=stats.tmean(data),
            scale=stats.sem(data)
        )

    def t_test(self, group1, group2):
        """Perform an independent samples t-test."""
        self.__validator.validate_data(group1)
        self.__validator.validate_data(group2)

        return stats.ttest_ind(group1, group2)
