# Simple Calculator Program

print("🧮 Simple Calculator 🧮")
print("------------------------")

num1 = float(input("Enter first number: "))
operator = input("Enter operation (+, -, *, /): ")
num2 = float(input("Enter second number: "))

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
        print("Error: Division by zero not allowed!")
        exit()
else:
    print("Invalid operator. Please use +, -, * or /")
    exit()

print(f"Result: {num1} {operator} {num2} = {result}")
