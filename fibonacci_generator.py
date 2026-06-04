def fibonacci_generator(n):
    """Yield the first n Fibonacci numbers."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    count = 10
    print(f"First {count} Fibonacci numbers:")
    print(list(fibonacci_generator(count)))
