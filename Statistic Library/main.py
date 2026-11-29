
from statistics_library import (
    DescriptiveStatistics,
    ProbabilityCalculations,
    InferentialStatistics,
    StatisticalDistributions
)

# Initialize the classes
descriptive = DescriptiveStatistics()
probability = ProbabilityCalculations()
inferential = InferentialStatistics()
distributions = StatisticalDistributions()


# Sample data
data = [10, 20, 30, 40, 50]

print("===== STATISTICS LIBRARY TEST =====")

# 1. Descriptive Statistics
print("\n1. DESCRIPTIVE STATISTICS")

print("Mean:", descriptive.calculate_mean(data))
print("Median:", descriptive.calculate_median(data))
print("Mode:", descriptive.calculate_mode(data))
print("Range:", descriptive.calculate_range(data))
print("Variance:", descriptive.calculate_variance(data))
print("Standard Deviation:", descriptive.calculate_standard_deviation(data))

# 2. Probability Calculations
print("\n2. PROBABILITY CALCULATIONS")

print("Probability:", probability.calculate_probability(3, 10))
print("Complement:", probability.calculate_complement(0.3))

# 3. Inferential Statistics
print("\n3. INFERENTIAL STATISTICS")

print("Confidence Interval:", inferential.calculate_confidence_interval(data))
print("T-Test:", inferential.perform_t_test(
    [10, 20, 30, 40, 50],
    [15, 25, 35, 45, 55]
))

# 4. Statistical Distributions
print("\n4. STATISTICAL DISTRIBUTIONS")

print("Normal Distribution:", distributions.normal_distribution(0))
print("Binomial Distribution:", distributions.binomial_distribution(3, 10, 0.5))
print("Poisson Distribution:", distributions.poisson_distribution(2, 3))

# 5. OOP TEST
print("\n5. OOP TEST")

print("Descriptive Name:", descriptive.name)
print("Probability Name:", probability.name)
print("Inferential Name:", inferential.name)
print("Distributions Name:", distributions.name)
print("\n===== TEST COMPLETED =====")
