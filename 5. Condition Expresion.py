# Conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                          Print or assign one of two values based on a condition
#                          X if condition else Y


# Example 1
temp = int(input("Enter the Temprature: "))

weather = "Hot" if temp >= 30 else "Cold"
print(f"The weather is {weather}.")


# Example 2
user_age = int(input("Enter your age: "))

status = "Adult" if user_age >= 18 else "Child"
print(f"Your are {status}.")

# Example 3
num = int(input("Enter a number: "))
result = "Even" if num % 2 == 0 else "Odd"
print(f"The number is {num} : {result}")

