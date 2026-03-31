# Python Calculator

operator = input("Enter Operator (+, -, *, /): ")
while operator not in ["+", "-", "*", "/"]:
    print(f"You enter the wrong Operator: {operator}")
    operator = input("Enter Operator (+, -, *, /): ")
num1 = float(input("Enter The First Number: "))
num2 = float(input("Enter The Second Number: "))


if operator == "+":
    print(f"Total is : {round(num1 + num2, 3)}")

elif operator == "-":
    print(f"Total is : {round(num1 - num2, 3)}")
elif operator == "*":
    print(f"Total is : {round(num1 * num2, 3)}")
elif operator == "/":
    print(f"Total is : {round(num1 / num2, 3)}")
else:
    print(f"You enter the wrong Operator: {operator}")
