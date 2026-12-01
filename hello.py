# Первая программа на Python для учебного репозитория
print("Привет, GitHub! Это моя первая программа в репозитории.")


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    print("Числа Фибоначчи:", [fib(i) for i in range(10)])
