# Лабораторная 2: вычисление факториала
def factorial(n):
    if n < 0:
        raise ValueError("n должно быть >= 0")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    print("5! =", factorial(5))

# Пример: factorial(5) -> 120
