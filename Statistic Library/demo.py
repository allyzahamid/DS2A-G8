<<<<<<< HEAD
import os
import sys

# add this folder to the path so Python can find statistics_library
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from statistics_library import (
    DescriptiveStatistics,
    ProbabilityCalculations,
    InferentialStatistics,
    StatisticalDistributions
)
from statistics_library.core import DataValidator, StatisticalMethod


def try_error(description, function, *args):
    """Call a function that should fail and print the error."""
    try:
        function(*args)
        print(description, "-> no error")
    except (TypeError, ValueError) as error:
        print(description, "->", type(error).__name__ + ":", error)


# create one object from each class
validator = DataValidator()
descriptive = DescriptiveStatistics()
probability = ProbabilityCalculations()
inferential = InferentialStatistics()
distributions = StatisticalDistributions()

# sample data: exam scores of two groups
scores_a = [72, 85, 90, 66, 78, 85, 92, 70, 85, 60]
scores_b = [65, 70, 75, 60, 68, 72, 80, 62, 70, 58]

print("===== STATISTICS LIBRARY DEMO =====")
print("Scores A:", scores_a)
print("Scores B:", scores_b)


# 1. Data validation
print("\n1. DATA VALIDATION")

print("List is valid:", validator.validate_data(scores_a))
print("Tuple is valid:", validator.validate_data((1, 2.5, 3)))

# these should all give an error
try_error("Empty list", validator.validate_data, [])
try_error("String", validator.validate_data, "12345")
try_error("Boolean in list", validator.validate_data, [True, 2, 3])
try_error("Text as first value", validator.validate_data, ["a", 2, 3])


# 2. Descriptive statistics
print("\n2. DESCRIPTIVE STATISTICS")

print("Mean:", descriptive.calculate_mean(scores_a))
print("Median:", descriptive.calculate_median(scores_a))
print("Mode:", descriptive.calculate_mode(scores_a))
print("Range:", descriptive.calculate_range(scores_a))
print("Variance:", round(descriptive.calculate_variance(scores_a), 4))
print("Standard Deviation:", round(descriptive.calculate_standard_deviation(scores_a), 4))
print("calculate() (same as mean):", descriptive.calculate(scores_a))

# variance and standard deviation need at least 2 values
try_error("Variance of one value", descriptive.calculate_variance, [5])


# 3. Probability calculations
print("\n3. PROBABILITY CALCULATIONS")

# 3 red marbles out of 10
p_red = probability.calculate_probability(3, 10)
print("Probability of red:", p_red)
print("Complement:", probability.calculate_complement(p_red))
print("calculate([1, 6]):", round(probability.calculate([1, 6]), 4))

try_error("Total is 0", probability.calculate_probability, 1, 0)
try_error("Favorable more than total", probability.calculate_probability, 11, 10)
try_error("Complement of 1.5", probability.calculate_complement, 1.5)


# 4. Inferential statistics
print("\n4. INFERENTIAL STATISTICS")

# confidence interval of scores_a
low, high = inferential.calculate_confidence_interval(scores_a)
print("95% Confidence Interval:", round(low, 2), "to", round(high, 2))
low, high = inferential.calculate_confidence_interval(scores_a, 0.99)
print("99% Confidence Interval:", round(low, 2), "to", round(high, 2))

# t-test between the two groups
result = inferential.perform_t_test(scores_a, scores_b)
print("T-Test statistic:", round(result.statistic, 4))
print("T-Test p-value:", round(result.pvalue, 4))
print("Degrees of freedom:", result.df)

if result.pvalue < 0.05:
    print("p-value is below 0.05, so the groups are significantly different.")
else:
    print("p-value is 0.05 or more, so no significant difference.")

try_error("Confidence interval of one value", inferential.calculate_confidence_interval, [5])
try_error("Confidence of 1.5", inferential.calculate_confidence_interval, scores_a, 1.5)
try_error("T-test with empty group", inferential.perform_t_test, scores_a, [])


# 5. Statistical distributions
print("\n5. STATISTICAL DISTRIBUTIONS")

print("Normal at x = 0:", round(distributions.normal_distribution(0), 4))
print("Normal at x = 1:", round(distributions.normal_distribution(1), 4))
print("Normal (mean 100, sd 15) at x = 100:",
      round(distributions.normal_distribution(100, 100, 15), 4))

# 3 heads in 10 coin flips
print("Binomial (3 heads in 10 flips):", round(distributions.binomial_distribution(3, 10, 0.5), 4))
print("Binomial (5 heads in 10 flips):", round(distributions.binomial_distribution(5, 10, 0.5), 4))

# 2 calls in an hour if the average is 3 calls per hour
print("Poisson (2 calls, rate 3):", round(distributions.poisson_distribution(2, 3), 4))
print("Poisson (0 calls, rate 3):", round(distributions.poisson_distribution(0, 3), 4))
print("calculate([2, 3]):", round(distributions.calculate([2, 3]), 4))

try_error("Standard deviation of 0", distributions.normal_distribution, 0, 0, 0)
try_error("More successes than trials", distributions.binomial_distribution, 11, 10, 0.5)
try_error("Probability of 1.2", distributions.binomial_distribution, 3, 10, 1.2)
try_error("Poisson x is a decimal", distributions.poisson_distribution, 2.5, 3)
try_error("Negative rate", distributions.poisson_distribution, 2, -1)


# 6. OOP
print("\n6. OOP TEST")

all_objects = [descriptive, probability, inferential, distributions]

# abstraction: the parent class cannot be created
try_error("Create StatisticalMethod", StatisticalMethod)

# inheritance
for obj in all_objects:
    print(obj.name, "inherits from StatisticalMethod:", isinstance(obj, StatisticalMethod))

# encapsulation: name is a read-only property
print("Name (property):", descriptive.name)
print("Name (_name):", descriptive._name)
try:
    descriptive.name = "Other"
except AttributeError as error:
    print("Cannot change name -> AttributeError:", error)
print("Can we get descriptive.__validator?", hasattr(descriptive, "__validator"))

# polymorphism: same method name, different result
print("Descriptive calculate():", descriptive.calculate(scores_a))
print("Probability calculate():", probability.calculate([3, 10]))
low, high = inferential.calculate_confidence_interval(scores_a)
print("Inferential calculate():", round(low, 2), "to", round(high, 2))
print("Distributions calculate():", round(distributions.calculate([2, 3]), 4))

# composition: these two classes have a DataValidator inside
for obj in all_objects:
    private_name = "_" + type(obj).__name__ + "__validator"
    print(obj.name, "has a DataValidator:", hasattr(obj, private_name))


# 7. All classes together
print("\n7. ALL CLASSES TOGETHER")

# step 1: validate
print("Scores A valid:", validator.validate_data(scores_a))
print("Scores B valid:", validator.validate_data(scores_b))

# step 2: describe the data
mean_a = descriptive.calculate_mean(scores_a)
sd_a = descriptive.calculate_standard_deviation(scores_a)
mean_b = descriptive.calculate_mean(scores_b)
print("Mean A:", mean_a)
print("Standard deviation A:", round(sd_a, 4))
print("Mean B:", mean_b)

# step 3: probability of passing (pass mark is 75)
passed = len([score for score in scores_a if score >= 75])
p_pass = probability.calculate_probability(passed, len(scores_a))
print("Students who passed:", passed)
print("P(pass):", p_pass)
print("P(fail):", probability.calculate_complement(p_pass))

# step 4: confidence interval and t-test
low, high = inferential.calculate_confidence_interval(scores_a)
print("95% CI of mean A:", round(low, 2), "to", round(high, 2))
print("T-test p-value A vs B:", round(inferential.perform_t_test(scores_a, scores_b).pvalue, 4))

# step 5: use the earlier results in the distributions
print("P(exactly 3 of 5 students pass):",
      round(distributions.binomial_distribution(3, 5, p_pass), 4))
print("Normal density at mean A:",
      round(distributions.normal_distribution(mean_a, mean_a, sd_a), 4))


# 8. Known problem in DataValidator
print("\n8. KNOWN PROBLEM")

# In data_validator.py the "return True" is inside the for loop,
# so only the first value is checked.
try:
    validator.validate_data([1, "a", 3])
    print("[1, 'a', 3] was accepted (it should be rejected)")
except TypeError as error:
    print("[1, 'a', 3] was rejected:", error)

print("\n===== DEMO COMPLETED =====")
=======
ako = 10
if ako == 10:
    print("balik na tayo")
else:
    print("ambot nmo")
>>>>>>> a72ede3e00dc768092a0945d490ef3b7c914bbc1
