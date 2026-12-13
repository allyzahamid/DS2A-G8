# DS2A-G8
OOP final project of group DS2A-G8

## Project Title: Statly - A Python Statistics Library

## Project Overview

Statly is a Python library made up of reusable classes and methods for common statistical calculations.

The library is organized into four groups of calculations:

- descriptive statistics
- probability calculations
- inferential statistics
- statistical distributions

All four are built on a shared parent class, so the library also demonstrates the main principles of Object-Oriented Programming (OOP): abstraction, encapsulation, inheritance, and polymorphism.

## Features

### 1. Core
| Class | Description |
|---|---|
| `Stats_Method` | Abstract parent class of all statistical classes. Holds the data, validates it through `validate_data()`, and declares `calculate()`. |
| `Validator` | Checks input data using `isNumeric()`, `isEmpty()` and `hasInvalid()`. |

### 2. Descriptive Statistics (`Descriptive`)
| Method | Description |
|---|---|
| `mean()` | Returns the average |
| `median()` | Returns the middle value |
| `mode()` | Returns the most frequent value |
| `variance()` | Returns the variance |
| `std_dev()` | Returns the standard deviation |

### 3. Probability Calculations (`Probability`)
| Method | Description |
|---|---|
| `basic_prob()` | Returns the probability of an event |

### 4. Inferential Statistics (`Inferential`)
| Method | Description |
|---|---|
| `conf_int()` | Returns a confidence interval |
| `h_test()` | Performs a hypothesis test |

### 5. Statistical Distributions (`Stats_Dist`)
| Method | Description |
|---|---|
| `normal_dist()` | Calculates a normal distribution probability |
| `binomial_dist()` | Calculates a binomial distribution probability |
| `poisson_dist()` | Calculates a Poisson distribution probability |

## OOP Concepts Implemented

| Concept | Where it is used |
|---|---|
| Classes and Objects | Each statistical area is a class. |
| Abstraction | `Stats_Method` is an abstract class that declares `calculate()`. |
| Inheritance | `Descriptive`, `Probability`, `Inferential` and `Stats_Dist` inherit from `Stats_Method`. |
| Encapsulation | The data is stored in the protected attribute `data`. |
| Polymorphism | Each child class provides its own version of `calculate()`. |
| Composition | `Stats_Method` contains a `Validator`. |

## Project Structure

```
DS2A-G8/
├── Statistic Library/
│   ├── main.py                              # Demo script
│   └── statistics_library/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── statistical_method.py
│       │   └── data_validator.py
│       ├── descriptive/
│       │   ├── __init__.py
│       │   └── descriptive_statistics.py
│       ├── probability/
│       │   ├── __init__.py
│       │   └── probability_calculations.py
│       ├── inferential/
│       │   ├── __init__.py
│       │   └── inferential_statistics.py
│       └── distributions/
│           ├── __init__.py
│           └── statistical_distributions.py
├── final-uml.md                             # UML class diagram (Mermaid)
├── LICENSE                                  # MIT License
├── .gitignore
└── README.md
```

## Installation and Setup

### Requirements
- Python 3
- SciPy (used by the inferential statistics and distributions modules)

### Steps

1. Clone the repository
   ```
   git clone https://github.com/allyzahamid/DS2A-G8.git
   ```
2. Go to the project folder
   ```
   cd "DS2A-G8/Statistic Library"
   ```
3. Install SciPy
   ```
   pip install scipy
   ```

## How to Use

From inside the `Statistic Library` folder, run the demo program:

```
python main.py
```

## Project Documentation

### UML Class Diagram
The UML class diagram is in [`final-uml.md`](final-uml.md). It shows:

- `Stats_Method` as the abstract parent class
- the four child classes that inherit from it: `Descriptive`, `Probability`, `Inferential` and `Stats_Dist`
- the `Validator` class, contained in `Stats_Method` (composition)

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
