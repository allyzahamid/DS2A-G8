from statistics_library.core.stats_method import Stats_Method

class Probability(Stats_Method):
    """Performs basic probability calculations."""

    def calculate(self):
        return self.basic_prob()

    def basic_prob(self):
        if not all(value in (0, 1) for value in self._data):
            raise ValueError("Data must contain only 0 and 1.")

        return sum(self._data) / len(self._data)

    @staticmethod
    def validate_prob(value):
        if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not 0 <= value <= 1):
            raise ValueError("Probability must be between 0 and 1.")

    @staticmethod
    def joint_prob(pA, pB):
        """Calculate joint probability for independent events."""
        Probability.validate_prob(pA)
        Probability.validate_prob(pB)

        return pA * pB

    @staticmethod
    def joint_comp(pA, pB):
        """Calculate the complement of the joint probability."""
        joint = Probability.joint_prob(pA, pB)

        return 1 - joint
