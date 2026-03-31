
user_num = int(input("Enter a number: "))

# Beginner's way
if user_num % 2 == 0:
    print(f"The number {user_num} is Even.")
else:
    print(f"The number {user_num} is Odd.")

# Conditional expression way
# Formula = X if condition else Y
result = "Even" if user_num % 2 == 0 else "Odd"
print(f"The number {user_num} is {result}.")

