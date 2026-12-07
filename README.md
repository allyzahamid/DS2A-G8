# Statly: A Python Statistics Library
OOP final project of group DS2A-G8

## Project Overview

Statly is a Python library made up of reusable classes and methods for common statistical calculations. Instead of writing the formulas yourself, you can import the library and call its methods directly. Every formula is implemented from scratch in pure Python, so Statly needs no external packages.

The library is organized into four groups of calculations:

- descriptive statistics
- probability calculations
- inferential statistics
- statistical distributions

All four are built on a shared parent class, so the library also demonstrates the main principles of Object-Oriented Programming (OOP): abstraction, encapsulation, inheritance, polymorphism, and composition.

## Features

### 1. Core
Provides the foundation and shared functionality of the library.

| Class | Description |
|---|---|
| `StatisticalMethod` | Abstract parent class of all statistical classes. Stores the class name and requires every child class to define a `calculate()` method. |
| `DataValidator` | Checks that input data is a non-empty list or tuple of numbers before a calculation runs. |

### 2. Descriptive Statistics (`DescriptiveStatistics`)
Summarizes and describes a dataset.

| Method | Description |
|---|---|
| `mean(data)` | Returns the average |
| `median(data)` | Returns the middle value |
| `mode(data, order="asc")` | Returns the most frequent value. If values tie, `order="asc"` returns the lowest and `"desc"` the highest |
| `sort(data, order="asc")` | Returns the data sorted lowest to highest (`"asc"`) or highest to lowest (`"desc"`) |
| `range(data)` | Returns the highest value minus the lowest value |
| `variance(data)` | Returns the sample variance (needs at least 2 values) |
| `standard_deviation(data)` | Returns the sample standard deviation (needs at least 2 values) |

**`order` example.** The `order` argument (`"asc"` or `"desc"`, default `"asc"`) controls sort direction:

```python
descriptive = DescriptiveStatistics()
print(descriptive.sort([30, 10, 20], order="desc"))   # [30, 20, 10]
print(descriptive.mode([1, 1, 2, 2, 3]))              # 1  (tie -> lowest)
print(descriptive.mode([1, 1, 2, 2, 3], order="desc"))  # 2  (tie -> highest)
```

### 3. Probability Calculations (`ProbabilityCalculations`)
Calculates the likelihood of an event happening.

| Method | Description |
|---|---|
| `probability(favorable, total)` | Returns favorable outcomes divided by total outcomes |
| `complement(probability)` | Returns the probability that an event will not happen (1 − p) |
| `joint_probability(probability1, probability2)` | Returns the probability of two independent events happening together (p1 × p2) |
| `joint_complement(probability1, probability2)` | Returns the probability that two independent events do not both happen (1 − p1 × p2) |

**Joint complement example.** If two independent events have probabilities 0.5 and 0.4, they both happen with probability 0.2, so the chance that they do *not* both happen is 0.8:

```python
probability = ProbabilityCalculations()
print(probability.joint_probability(0.5, 0.4))   # 0.2
print(probability.joint_complement(0.5, 0.4))    # 0.8
```

### 4. Inferential Statistics (`InferentialStatistics`)
Uses sample data to make conclusions or estimates about a larger population.

| Method | Description |
|---|---|
| `confidence_interval(data, confidence=0.95)` | Returns the confidence interval for the mean using the t-distribution |
| `t_test(group1, group2)` | Performs an independent samples t-test between two groups |

### 5. Statistical Distributions (`StatisticalDistributions`)
Calculates probabilities using different distribution models.

| Method | Description |
|---|---|
| `normal_distribution(x, mean=0, standard_deviation=1)` | Returns the normal probability density at x |
| `binomial_distribution(x, trials, probability)` | Returns the probability of exactly x successes in a given number of trials |
| `poisson_distribution(x, rate)` | Returns the probability of exactly x events given an average rate |

Each class also raises a clear error message (`TypeError` or `ValueError`) when it receives invalid input, such as an empty list, non-numeric values, or a probability outside 0 to 1.

## OOP Concepts Implemented

| Concept | Where it is used |
|---|---|
| Classes and Objects | Each statistical area is a class. Objects are created in `main.py`, for example `descriptive = DescriptiveStatistics()`. |
| Abstraction | `StatisticalMethod` inherits from Python's `ABC` and declares `calculate()` as an `@abstractmethod`, so it cannot be used directly and every child class must implement `calculate()`. |
| Inheritance | `DescriptiveStatistics`, `ProbabilityCalculations`, `InferentialStatistics` and `StatisticalDistributions` all inherit from `StatisticalMethod`. |
| Encapsulation | The class name is stored in a protected attribute `_name` and read through the `name` property. |
| Polymorphism | Every child class overrides `calculate()` in its own way: the mean for `DescriptiveStatistics`, a probability for `ProbabilityCalculations`, a confidence interval for `InferentialStatistics`, and a Poisson probability for `StatisticalDistributions`. |
| Composition | `DescriptiveStatistics` and `InferentialStatistics` each create a `DataValidator` in their `__init__` and keep it as a private attribute (`self.__validator`), so a `DescriptiveStatistics` object *has a* `DataValidator`. The validator is created with the object and used by its methods to check data before calculating. |

## Project Structure

```
DS2A-G8/
├── Statistic Library/
│   ├── main.py                              # Short script that tests all classes
│   ├── demo.py                              # Longer demo with error cases and OOP checks
│   └── statistics_library/
│       ├── __init__.py                      # Exposes the four main classes
│       ├── core/
│       │   ├── __init__.py
│       │   ├── statistical_method.py        # StatisticalMethod (abstract parent class)
│       │   ├── data_validator.py            # DataValidator
│       │   └── _math.py                     # Pure-Python helpers for the t-distribution
│       ├── descriptive/
│       │   ├── __init__.py
│       │   └── descriptive_statistics.py    # DescriptiveStatistics
│       ├── probability/
│       │   ├── __init__.py
│       │   └── probability_calculations.py  # ProbabilityCalculations
│       ├── inferential/
│       │   ├── __init__.py
│       │   └── inferential_statistics.py    # InferentialStatistics
│       └── distributions/
│           ├── __init__.py
│           └── statistical_distributions.py # StatisticalDistributions
├── uml.md                                   # UML class diagram (Mermaid)
├── LICENSE                                  # MIT License
├── .gitignore
└── README.md
```

## Installation and Setup

### Requirements
- Python 3.8 or newer
- No external packages (everything is implemented from scratch)

### Steps

1. Clone the repository
   ```
   git clone https://github.com/allyzahamid/DS2A-G8.git
   ```
2. Go to the project folder (the quotes are needed because the folder name has a space)
   ```
   cd "DS2A-G8/Statistic Library"
   ```
3. Run the demo (see below). No `pip install` step is needed because Statly has no dependencies.

## How to Use

### Run the demo program
From inside the `Statistic Library` folder, run:

```
python main.py
```

This runs every class and prints the results to the terminal.

### Use the library in your own code
Create a Python file inside the `Statistic Library` folder, then import the classes you need:

```python
from statistics_library import (
    DescriptiveStatistics,
    ProbabilityCalculations,
    InferentialStatistics,
    StatisticalDistributions
)

data = [10, 20, 30, 40, 50]

descriptive = DescriptiveStatistics()
print(descriptive.mean(data))                     # 30.0
print(descriptive.standard_deviation(data))       # 15.811388300841896
print(descriptive.sort(data, order="desc"))       # [50, 40, 30, 20, 10]

probability = ProbabilityCalculations()
print(probability.probability(3, 10))              # 0.3
print(probability.joint_probability(0.5, 0.4))     # 0.2
print(probability.joint_complement(0.5, 0.4))      # 0.8

inferential = InferentialStatistics()
print(inferential.confidence_interval(data))      # (10.36..., 49.63...)

distributions = StatisticalDistributions()
print(distributions.binomial_distribution(3, 10, 0.5))  # 0.1171875
```

## Sample Output

Output of `python main.py`:

```
===== STATLY: A PYTHON STATISTICS LIBRARY - TEST =====

1. DESCRIPTIVE STATISTICS
Mean: 30.0
Median: 30
Mode: 10
Mode (desc): 50
Sorted (desc): [50, 40, 30, 20, 10]
Range: 40
Variance: 250.0
Standard Deviation: 15.811388300841896

2. PROBABILITY CALCULATIONS
Probability: 0.3
Complement: 0.7
Joint Probability: 0.2
Joint Complement: 0.8

3. INFERENTIAL STATISTICS
Confidence Interval: (10.367568385224448, 49.632431614775555)
T-Test: TTestResult(statistic=-0.5, pvalue=0.6305360755569767, df=8)

4. STATISTICAL DISTRIBUTIONS
Normal Distribution: 0.3989422804014327
Binomial Distribution: 0.1171875
Poisson Distribution: 0.22404180765538786

5. OOP TEST
Descriptive Name: DescriptiveStatistics
Probability Name: ProbabilityCalculations
Inferential Name: InferentialStatistics
Distributions Name: StatisticalDistributions

===== TEST COMPLETED =====
```

## Project Documentation

### UML Class Diagram
The UML class diagram is in `uml.md`. It shows:

- `StatisticalMethod` as the abstract parent class
- the four statistical classes that inherit from it
- the `DataValidator` class used for checking input data

## Group Information

**Course:** Object-Oriented Programming

**Section:** DS2A

**Group:** 8

### Members
- Allyza Nadla Hamid (Leader)
- Jewel Andrei Ayudtod
- Janar Daleon
- Amielle James Nicolas
- Marie Eugenie Tesocan
