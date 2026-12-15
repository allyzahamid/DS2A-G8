# DS2A-G8

OOP Final Project of Group DS2A-G8

## Statly: A Python Statistics Library

Statly is a Python library that provides reusable classes and methods for common statistical calculations. You give a class your data once, then call the methods you need instead of writing the formulas yourself. It uses only the Python standard library.

## Contents

- [Project Overview](#project-overview)
- [Installation and Setup](#installation-and-setup)
- [Quick Start](#quick-start)
- [Features](#features)
- [Input Rules and Errors](#input-rules-and-errors)
- [OOP Concepts Implemented](#oop-concepts-implemented)
- [Project Structure](#project-structure)
- [Limitations](#limitations)
- [Project Documentation](#project-documentation)
- [Group Information](#group-information)

## Project Overview

The library has four main groups:

- **Descriptive Statistics:** summarizes a dataset
- **Probability Calculations:** finds basic and joint probabilities
- **Inferential Statistics:** estimates and tests a population mean
- **Statistical Distributions:** normal, binomial, and Poisson

A Core module validates the data and provides a shared parent class for the four groups.

## Installation and Setup

### Requirements

- Python 3.8 or later
- No third-party packages

### Install from PyPI

```bash
pip install statly-ds2a-g8
```

After installing, import it in Python:

```python
import statistics_library
```

### Run the Demo from Source

1. Clone the repository.

```bash
git clone https://github.com/allyzahamid/DS2A-G8.git
```

2. Go to the project folder.

```bash
cd "DS2A-G8/Statistic Library"
```

3. Run the interactive demo.

```bash
python main.py
```

The demo opens a menu for data validation, the four statistics groups, and an OOP demonstration.

## Quick Start

Run your script from inside the `Statistic Library` folder.

### Descriptive Statistics

```python
from statistics_library import Descriptive

stats = Descriptive([4, 8, 6, 5, 3, 8])

print(stats.mean())                  # 5.666666666666667
print(stats.median())                # 5.5
print(stats.mode())                  # [8]
print(stats.sort_data("descending")) # [8, 8, 6, 5, 4, 3]
print(stats.calculate())             # mean, median, mode, variance, std. deviation
```

### Probability

The data must contain only `1` (event happened) and `0` (it did not).

```python
from statistics_library import Probability

trials = Probability([1, 0, 1, 1, 0])

print(trials.basic_prob())              # 0.6
print(Probability.joint_prob(0.5, 0.4)) # 0.2
print(Probability.joint_comp(0.5, 0.4)) # 0.8
```

### Inferential Statistics

```python
from statistics_library import Inferential

sample = Inferential([10, 12, 11, 13, 14])

print(sample.mean())     # 12.0
print(sample.conf_int()) # about (10.61, 13.39)
print(sample.h_test(10)) # Z about 2.83, p about 0.0047, reject the null hypothesis
```

### Distributions

```python
from statistics_library import Distributions

print(Distributions.normal_dist(0))            # about 0.3989
print(Distributions.binomial_dist(10, 3, 0.5)) # 0.1171875
print(Distributions.poisson_dist(2, 3))        # about 0.2240 (x = 2, rate = 3)
```

## Features

### 1. Core

| Class | Description |
|---|---|
| `Stats_Method` | Abstract parent class. Stores and validates the data, and requires child classes to implement `calculate()`. |
| `Validator` | Checks whether the data is empty, non-numeric, or contains invalid values. |

| Validator method | Description |
|---|---|
| `isEmpty(data)` | Checks whether the data is empty. |
| `isNumeric(data)` | Checks whether all values are numbers. |
| `hasInvalid(data)` | Checks for empty, non-numeric, or non-finite values. |

### 2. Descriptive Statistics (`Descriptive`)

| Method | Description |
|---|---|
| `calculate()` | Returns the mean, median, mode, variance, and standard deviation together. |
| `mean()` | Calculates the average. |
| `median()` | Finds the middle value. |
| `mode()` | Returns a list of the most frequent value or values. |
| `variance()` | Calculates the population variance. |
| `std_dev()` | Calculates the population standard deviation. |
| `sort_data(order="ascending")` | Sorts in `"ascending"` or `"descending"` order. |

### 3. Probability Calculations (`Probability`)

| Method | Description |
|---|---|
| `calculate()` | Same result as `basic_prob()`. |
| `basic_prob()` | Calculates the share of `1` values in the data. |
| `validate_prob(value)` | Raises an error if the value is not between 0 and 1. |
| `joint_prob(pA, pB)` | Joint probability of two independent events. |
| `joint_comp(pA, pB)` | Complement of the joint probability: `1 - (pA * pB)`. |

### 4. Inferential Statistics (`Inferential`)

| Method | Description |
|---|---|
| `calculate()` | Returns the sample mean and 95% confidence interval. |
| `mean()` | Calculates the sample mean. |
| `conf_int(confidence=0.95)` | Confidence interval at 0.90, 0.95, or 0.99. |
| `h_test(pop_mean, alpha=0.05)` | Two-tailed Z-test. Returns the Z-score, p-value, alpha, and decision. |

### 5. Statistical Distributions (`Distributions`)

| Method | Description |
|---|---|
| `calculate()` | Normal density of each stored value, using the data's mean and standard deviation. |
| `normal_dist(x, mean=0, std_dev=1)` | Normal probability density. |
| `binomial_dist(n, x, p)` | Probability of `x` successes in `n` trials. |
| `poisson_dist(x, rate)` | Probability of `x` events at an average `rate`. |

## Input Rules and Errors

The library raises a `ValueError` when input cannot be used, for example:

- The data is empty, has text or `True`/`False`, or has `NaN` or infinity.
- `basic_prob()` receives values other than `0` and `1`.
- `conf_int()` or `h_test()` receives fewer than two values.
- A probability is outside the range 0 to 1.
- A standard deviation is zero where it is needed as a divisor.

## OOP Concepts Implemented

| Concept | Where it is used |
|---|---|
| Classes and Objects | Each statistical area has its own class. |
| Abstraction | `Stats_Method` is an abstract class that requires `calculate()`. |
| Inheritance | `Descriptive`, `Probability`, `Inferential`, and `Distributions` inherit from `Stats_Method`. |
| Encapsulation | The data is kept in the protected `_data` attribute. The `data` property returns a copy. |
| Polymorphism | Each child class implements `calculate()` in its own way. |
| Composition | Each `Stats_Method` object creates and owns a `Validator` object. |

## Project Structure

```text
DS2A-G8/
├── Statistic Library/
│   ├── main.py
│   ├── demo.py
│   └── statistics_library/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── stats_method.py
│       │   └── validator.py
│       ├── descriptive/
│       │   ├── __init__.py
│       │   └── descriptive.py
│       ├── probability/
│       │   ├── __init__.py
│       │   └── probability.py
│       ├── inferential/
│       │   ├── __init__.py
│       │   └── inferential.py
│       └── distributions/
│           ├── __init__.py
│           └── distributions.py
├── final-uml.md
├── LICENSE
├── .gitignore
└── README.md
```

## Limitations

- `h_test()` and `conf_int()` use Z-values, so they are most reliable for large samples.
- `joint_prob()` and `joint_comp()` assume the two events are independent.

## Project Documentation

### UML Class Diagram

The UML class diagram is in [`final-uml.md`](final-uml.md). It shows:

- `Stats_Method` as the abstract parent class
- The four statistical classes that inherit from it
- `Validator` as a separate class owned by the parent class through composition
- The methods of each class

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

## License

This project is under the MIT License. See [LICENSE](LICENSE).
