
from statistics_library import (
    Descriptive,
    Probability,
    Inferential,
    Distributions,
    Validator
)


# ======================================================
# 1. DISPLAY HEADER
# ======================================================

def display_header():
    print("\n" + "=" * 55)
    print("          STATISTICS LIBRARY DEMONSTRATION")
    print("=" * 55)


# ======================================================
# 2. GET USER DATA
# ======================================================

def get_data():
    while True:
        try:
            values = input("\nEnter numbers separated by commas: ")
            data = [float(x.strip()) for x in values.split(",")]

            if len(data) == 0:
                print("Please enter at least one number.")
                continue

            return data

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# ======================================================
# 3. DATA VALIDATION
# ======================================================

def data_validation():
    print("\n--- DATA VALIDATION ---")

    validator = Validator()
    data = get_data()

    print("\nValidation Results:")
    print("Numeric Data:", validator.isNumeric(data))
    print("Has Invalid Values:", validator.hasInvalid(data))


# ======================================================
# 4. DESCRIPTIVE STATISTICS
# ======================================================

def descriptive_statistics():
    print("\n--- DESCRIPTIVE STATISTICS ---")

    data = get_data()
    descriptive = Descriptive(data)

    print("\nOriginal Data:", descriptive.data)
    print("Mean:", descriptive.mean())
    print("Median:", descriptive.median())
    print("Mode:", descriptive.mode())
    print("Variance:", descriptive.variance())
    print("Standard Deviation:", descriptive.std_dev())
    print("Ascending:", descriptive.sort_data())
    print("Descending:", descriptive.sort_data("descending"))

    print("\nComplete Results:")
    print(descriptive.calculate())


# ======================================================
# 5. PROBABILITY CALCULATIONS
# ======================================================

def probability_calculations():
    print("\n--- PROBABILITY CALCULATIONS ---")

    data = get_data()
    probability = Probability(data)

    print("\nStored Data:", probability.data)
    print("Basic Probability:", probability.basic_prob())

    print("\nEnter probabilities for joint calculations.")

    try:
        p_a = float(input("Enter P(A): "))
        p_b = float(input("Enter P(B): "))

        print("Joint Probability:", probability.joint_prob(p_a, p_b))
        print("Joint Complement:", probability.joint_comp(p_a, p_b))

    except ValueError:
        print("Invalid probability input.")


# ======================================================
# 6. INFERENTIAL STATISTICS
# ======================================================

def inferential_statistics():
    print("\n--- INFERENTIAL STATISTICS ---")

    data = get_data()
    inferential = Inferential(data)

    print("\nMean:", inferential.mean())

    print("90% Confidence Interval:",
          inferential.conf_int(0.90))

    print("95% Confidence Interval:",
          inferential.conf_int(0.95))

    print("99% Confidence Interval:",
          inferential.conf_int(0.99))

    try:
        pop_mean = float(input("\nEnter hypothesized population mean: "))
        alpha = float(input("Enter significance level (e.g. 0.05): "))

        print("\nHypothesis Test:")
        print(inferential.h_test(pop_mean, alpha))

    except ValueError:
        print("Invalid input.")

    print("\nComplete Results:")
    print(inferential.calculate())


# ======================================================
# 7. STATISTICAL DISTRIBUTIONS
# ======================================================

def statistical_distributions():
    print("\n--- STATISTICAL DISTRIBUTIONS ---")

    data = get_data()
    distributions = Distributions(data)

    print("\nStored Data:", distributions.data)

    try:
        value = float(input("\nEnter a value for Normal Distribution: "))
        print("Normal Distribution:",
              distributions.normal_dist(value))

        n = int(input("\nEnter number of trials for Binomial: "))
        x = int(input("Enter number of successes: "))
        p = float(input("Enter probability of success: "))

        print("Binomial Distribution:",
              distributions.binomial_dist(n, x, p))

        lam = float(input("\nEnter lambda for Poisson: "))
        k = int(input("Enter number of occurrences: "))

        print("Poisson Distribution:",
              distributions.poisson_dist(lam, k))

    except ValueError:
        print("Invalid input.")

    print("\nComplete Normal Distribution Results:")
    print(distributions.calculate())


# ======================================================
# 8. OBJECT-ORIENTED PROGRAMMING
# ======================================================

def oop_demonstration():
    print("\n--- OBJECT-ORIENTED PROGRAMMING ---")

    descriptive = Descriptive([10, 20, 30, 40, 50])
    probability = Probability([1, 0, 1, 0, 1])
    inferential = Inferential([10, 20, 30, 40, 50])
    distributions = Distributions([10, 20, 30, 40, 50])

    print("Descriptive Object:", type(descriptive).__name__)
    print("Probability Object:", type(probability).__name__)
    print("Inferential Object:", type(inferential).__name__)
    print("Distributions Object:", type(distributions).__name__)

    print("\nValidator Composition:")
    print("Validator Object:",
          type(descriptive._validator).__name__)


# ======================================================
# 9. MAIN MENU
# ======================================================

def main():

    while True:

        display_header()

        print("\nMAIN MENU")
        print("-" * 55)
        print("1. Data Validation")
        print("2. Descriptive Statistics")
        print("3. Probability Calculations")
        print("4. Inferential Statistics")
        print("5. Statistical Distributions")
        print("6. Object-Oriented Programming")
        print("0. Exit")

        print("-" * 55)

        choice = input("Enter your choice: ")

        if choice == "1":
            data_validation()

        elif choice == "2":
            descriptive_statistics()

        elif choice == "3":
            probability_calculations()

        elif choice == "4":
            inferential_statistics()

        elif choice == "5":
            statistical_distributions()

        elif choice == "6":
            oop_demonstration()

        elif choice == "0":
            print("\nThank you for using the Statistics Library!")
            print("=" * 55)
            break

        else:
            print("\nInvalid choice! Please select from 0 to 6.")

        input("\nPress ENTER to return to the main menu...")


# ======================================================
# 10. PROGRAM EXECUTION
# ======================================================

if __name__ == "__main__":
    main()
