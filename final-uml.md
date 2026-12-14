```mermaid
classDiagram

    class Stats_Method {
        <<abstract>>
        #data: list
        +__init__(data)
        +validate_data()
        +calculate()*
    }

    class Descriptive {
        +calculate()
        +mean()
        +median()
        +mode()
        +variance()
        +std_dev()
    }

    class Probability {
        +calculate()
        +basic_prob()
    }

    class Inferential {
        +calculate()
        +conf_int()
        +h_test()
    }

    class Distributions {
        +calculate()
        +normal_dist()
        +binomial_dist()
        +poisson_dist()
    }

    class Validator {
        +isNumeric()
        +isEmpty()
        +hasInvalid()
    }

    Stats_Method <|-- Descriptive
    Stats_Method <|-- Probability
    Stats_Method <|-- Inferential
    Stats_Method <|-- Distributions
    Stats_Method *-- Validator : contains
    ```