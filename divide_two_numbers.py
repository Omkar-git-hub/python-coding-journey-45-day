def divide_two_numbers(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    try:
        result = divide_two_numbers(num1, num2)
        print(f"{num1} / {num2} = {result}")
    except ValueError as e:
        print(e)