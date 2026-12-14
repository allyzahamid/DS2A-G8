from abc import ABC, abstractmethod
from statistics_library.core.validator import Validator


class Stats_Method(ABC):
    """Base class for all statistical methods."""

    def __init__(self, data):
        self._data = list(data) if data is not None else []

        # Composition: StatisticalMethod owns a DataValidator object.
        self._validator = Validator()
        self.validate_data()

    @property
    def data(self):
        """Return a copy of the stored data."""
        return self._data.copy()

    def validate(self):
        if self._validator.hasInvalid(self._data):
            raise ValueError("Data must contain valid numerical values.")
        return True

    @abstractmethod
    def calculate(self):
        """Perform the statistical calculation."""
        pass
