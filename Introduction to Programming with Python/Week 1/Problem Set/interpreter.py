def main():
    expression = input("Enter an arithmetic expression: ")
    print(calc(expression))


def calc(expression):
    x, operator, z = expression.split()
    x = int(x)
    z = int(z)

    if operator == "+":
        result = x + z
    elif operator == "-":
        result = x - z
    elif operator == "*":
        result = x * z
    elif operator == "/":
        result = x / z

    return f"{result:.1f}"


main()
