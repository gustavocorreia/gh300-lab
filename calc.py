def fatorial(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result


def is_prime(num: int) -> bool:
    if isinstance(num, bool) or not isinstance(num, int):
        raise TypeError("num must be an integer.")
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def media(numbers) -> float:
    try:
        values = list(numbers)
    except TypeError:
        raise TypeError("numbers must be an iterable.") from None

    if not values:
        return 0

    if any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in values):
        raise TypeError("numbers must contain only integers or floats.")

    return sum(values) / len(values)
