from typing import Callable
import re


def generator_numbers(text: str):
    """
    Шукає всі дійсні числа, що записані без помилок
    і чітко відокремлені пробілами з обох боків
    """
    pattern = r'\s([+-]?\d+\.\d+)\s'
    for num in re.findall(pattern, text):
        yield float(num)


def sum_profit(text: str, func: Callable):
    total = 0
    for num in func(text):
        total += num
    return total


text = "Загальний дохід працівника складається з декількох " \
        "частин: 1000.01 як основний дохід, доповнений додатковими " \
        "надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
