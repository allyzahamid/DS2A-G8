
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

print("Mean:", descriptive.mean(data))
print("Median:", descriptive.median(data))
print("Mode:", descriptive.mode(data))
print("Range:", descriptive.range(data))
print("Variance:", descriptive.variance(data))
print("Standard Deviation:", descriptive.standard_deviation(data))

# 2. Probability Calculations
print("\n2. PROBABILITY CALCULATIONS")

print("Probability:", probability.probability(3, 10))
print("Complement:", probability.complement(0.3))
print("Joint_Probability:", probability.joint_probability(0.5, 0.4))   
print("Joint_Complement:", probability.joint_complement(0.5, 0.4))  

# 3. Inferential Statistics
print("\n3. INFERENTIAL STATISTICS")

print("Confidence Interval:", inferential.confidence_interval(data))
print("T-Test:", inferential.t_test(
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
