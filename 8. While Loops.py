# While Loop = execute some code WHILE some condition remains true

# Example 1
name = input("What is your name: ")

while name == "":
    print("Please enter your name")
    name = input("What is your name: ")

print(f"Hello {name}")
