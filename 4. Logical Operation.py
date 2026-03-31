# Logical Operation = evaluate multiple conditions (or, and, not)
#           or = at least one condition must be True
#           and = both conditions must be True
#           not = inverts the condition (not False, not True)


temp = float(input("Enter the Temperature: "))
is_sunny = input("Is it sunny? (Y/N): ")

if temp >= 30 and is_sunny == "Y":
    print("It's a Hot and sunny day!")

elif temp >= 30 and is_sunny == "N":
    print("It's a hot and cloudy day!")
else:
    print("It's not a nice day.")

