# Fibonacci Series - Recursive and Non-Recursive (Iterative) Approach

# Recursive function to calculate nth Fibonacci number
def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Non-recursive (Iterative) function to calculate nth Fibonacci number
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b


# -------- Main Program --------
if __name__ == "__main__":
    n = int(input("Enter the position (n) to find Fibonacci number: "))

    print("\n--- Fibonacci Calculation ---")
    print(f"Recursive Fibonacci of {n} is: {fibonacci_recursive(n)}")
    print(f"Iterative Fibonacci of {n} is: {fibonacci_iterative(n)}")

