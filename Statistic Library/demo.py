from statistics_library import (DescriptiveStatistics, ProbabilityCalculations, InferentialStatistics,
    StatisticalDistributions,)


validator = DataValidator()
descriptive = DescriptiveStatistics()
probability = ProbabilityCalculations()
inferential = InferentialStatistics()
distributions = StatisticalDistributions()
all_objects = [descriptive, probability, inferential, distributions]

scores_a = [72, 85, 90, 66, 78, 85, 92, 70, 85, 60]
scores_b = [65, 70, 75, 60, 68, 72, 80, 62, 70, 58]

def show(label, value, digits=4):
    """Print a label and a value (rounded if it is a float)."""
    if isinstance(value, float):
        value = round(value, digits)
    print(f"{label}: {value}")

def expect_errors(cases):
    """Each case is (description, function, *args); the call should fail."""
    for description, function, *args in cases:
        try:
            function(*args)
            print(f"{description} -> no error")
        except (TypeError, ValueError) as error:
            print(f"{description} -> {type(error).__name__}: {error}")

print("===== STATISTICS LIBRARY DEMO =====")
print("Scores A:", scores_a)
print("Scores B:", scores_b)

print("\n1. DATA VALIDATION")
show("List is valid", validator.validate_data(scores_a))
show("Tuple is valid", validator.validate_data((1, 2.5, 3)))
expect_errors([
    ("Empty list", validator.validate_data, []),
    ("String", validator.validate_data, "12345"),
    ("Boolean in list", validator.validate_data, [True, 2, 3]),
    ("Text as first value", validator.validate_data, ["a", 2, 3]),])

print("\n2. DESCRIPTIVE STATISTICS")
show("Mean", descriptive.calculate_mean(scores_a))
show("Median", descriptive.calculate_median(scores_a))
show("Mode", descriptive.calculate_mode(scores_a))
show("Range", descriptive.calculate_range(scores_a))
show("Variance", descriptive.calculate_variance(scores_a))
show("Standard deviation", descriptive.calculate_standard_deviation(scores_a))
expect_errors([("Variance of one value", descriptive.calculate_variance, [5])])

# 3. Probability
print("\n3. PROBABILITY CALCULATIONS")
p_red = probability.calculate_probability(3, 10)  # 3 red marbles out of 10
show("Probability of red", p_red)
show("Complement", probability.calculate_complement(p_red))
expect_errors([
    ("Total is 0", probability.calculate_probability, 1, 0),
    ("Favorable more than total", probability.calculate_probability, 11, 10),
    ("Complement of 1.5", probability.calculate_complement, 1.5),])

# 4. Inferential statistics
print("\n4. INFERENTIAL STATISTICS")
for level in (0.95, 0.99):
    low, high = inferential.calculate_confidence_interval(scores_a, level)
    print(f"{level:.0%} confidence interval: {low:.2f} to {high:.2f}")

result = inferential.perform_t_test(scores_a, scores_b)
show("T-test statistic", result.statistic)
show("T-test p-value", result.pvalue)
show("Degrees of freedom", result.df)
print("Significant difference (p < 0.05):", result.pvalue < 0.05)

expect_errors([
    ("Confidence interval of one value", inferential.calculate_confidence_interval, [5]),
    ("Confidence of 1.5", inferential.calculate_confidence_interval, scores_a, 1.5),
    ("T-test with empty group", inferential.perform_t_test, scores_a, []),])

# 5. Distributions
print("\n5. STATISTICAL DISTRIBUTIONS")
show("Normal at x = 0", distributions.normal_distribution(0))
show("Normal at x = 1", distributions.normal_distribution(1))
show("Normal (mean 100, sd 15) at x = 100", distributions.normal_distribution(100, 100, 15))
show("Binomial (3 heads in 10 flips)", distributions.binomial_distribution(3, 10, 0.5))
show("Binomial (5 heads in 10 flips)", distributions.binomial_distribution(5, 10, 0.5))
show("Poisson (2 calls, rate 3)", distributions.poisson_distribution(2, 3))
show("Poisson (0 calls, rate 3)", distributions.poisson_distribution(0, 3))
expect_errors([
    ("Standard deviation of 0", distributions.normal_distribution, 0, 0, 0),
    ("More successes than trials", distributions.binomial_distribution, 11, 10, 0.5),
    ("Probability of 1.2", distributions.binomial_distribution, 3, 10, 1.2),
    ("Poisson x is a decimal", distributions.poisson_distribution, 2.5, 3),
    ("Negative rate", distributions.poisson_distribution, 2, -1),])

# 6. OOP
print("\n6. OOP TEST")
expect_errors([("Create StatisticalMethod (abstraction)", StatisticalMethod)])

for obj in all_objects:
    # inheritance and composition
    private_name = f"_{type(obj).__name__}__validator"
    print(f"{obj.name}: inherits StatisticalMethod = {isinstance(obj, StatisticalMethod)}, "
          f"has DataValidator = {hasattr(obj, private_name)}")

try:
    descriptive.name = "Other"
except AttributeError as error:
    print("Cannot change name -> AttributeError:", error)

print("calculate() on each class:")
show("  Descriptive", descriptive.calculate(scores_a))
show("  Probability", probability.calculate([3, 10]))
show("  Inferential", inferential.calculate(scores_a) if hasattr(inferential, "calculate") else "n/a")
show("  Distributions", distributions.calculate([2, 3]))

print("\n7. ALL CLASSES TOGETHER")
mean_a = descriptive.calculate_mean(scores_a)
sd_a = descriptive.calculate_standard_deviation(scores_a)
passed = sum(score >= 75 for score in scores_a)  # pass mark is 75
p_pass = probability.calculate_probability(passed, len(scores_a))
show("Students who passed", passed)
show("P(pass)", p_pass)
show("P(fail)", probability.calculate_complement(p_pass))
show("P(exactly 3 of 5 pass)", distributions.binomial_distribution(3, 5, p_pass))
show("Normal density at mean A", distributions.normal_distribution(mean_a, mean_a, sd_a))

print("\n8. KNOWN PROBLEM")
expect_errors([("[1, 'a', 3] (should be rejected)", validator.validate_data, [1, "a", 3])])

print("\n===== DEMO COMPLETED =====")
