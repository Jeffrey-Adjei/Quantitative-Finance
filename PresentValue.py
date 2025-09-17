from math import exp

def future_discrete_value(investment: float, interest: float, years: int):
    future = investment * (1 + interest)**years
    return future

def present_discrete_value(investment: float, interest: float, years: int):
    present = investment / (1 + interest)**years
    return present

def future_continuous_value(investment: float, interest: float, years: int):
    return investment * exp(interest * years)

def present_continuous_value(investment: float, interest: float, years: int):
    return investment / exp(interest * years)

if __name__ == "__main__":
    # define the initial investment
    investment = 1000

    #define the interest rate
    interest = 0.03

    #define the time period
    years = 10

    print(f"Future discrete value of x: {future_discrete_value(investment, interest, years)}")
    print(f"Future continuous value of x: {future_continuous_value(investment, interest, years)}")
    print(f"Present discrete value of x: {present_discrete_value(investment, interest, years)}")
    print(f"Present continuous value of x: {present_continuous_value(investment, interest, years)}")
