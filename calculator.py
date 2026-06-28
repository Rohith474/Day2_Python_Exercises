num1 = float(input("Enter First Number: "))
operator = input("Enter Operator (+, -, *, /): ")
num2 = float(input("Enter Second Number: "))

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."

else:
    result = "Invalid Operator!"

print("\nResult:", result)