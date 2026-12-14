```mermaid
classDiagram
    class Stats_Method {
        <<abstract>>
        #_data: list
        #_validator: Validator
        +data() list
        +validate() bool
        +calculate()*
    }
    class Descriptive {
        +calculate()
        +mean()
        +median()
        +mode()
        +variance()
        +std_dev()
        +sort_data(order)
    }
    class Probability {
        +calculate()
        +basic_prob()
        +validate_prob(value)$
        +joint_prob(pA, pB)$
        +joint_comp(pA, pB)$
    }
    class Inferential {
        +calculate()
        +mean()
        +conf_int(confidence)
        +h_test(pop_mean, alpha)
    }
    class Distributions {
        +calculate()
        +normal_dist(x, mean, std_dev)$
        +binomial_dist(n, x, p)$
        +poisson_dist(x, rate)$
    }
    class Validator {
        +isEmpty(data)
        +isNumeric(data)
        +hasInvalid(data)
    }
    Stats_Method <|-- Descriptive
    Stats_Method <|-- Probability
    Stats_Method <|-- Inferential
    Stats_Method <|-- Distributions
    Stats_Method *-- Validator : contains
```
