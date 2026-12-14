import math

class Validator:
    """Checks if the given data is valid for statistical calculations."""

    def isEmpty(self, data):
        return data is None or len(data) == 0

    def isNumeric(self, data):
        if self.isEmpty(data):
            return False

        return all(isinstance(value, (int, float)) and not isinstance(value, bool)
            for value in data)

    def hasInvalid(self, data):
        if not self.isNumeric(data):
            return True

        return any(not math.isfinite(value) for value in data)
