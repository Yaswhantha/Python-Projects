# Temprature Conversion


unit = input("Enter the Your Unit(C / F): ")
while unit not in ["C" , "F"]:
    print(f"You enter the wrong Unit: {unit}")
    unit = input("Enter the unit (C / F): ")

temp = float(input("Enter the Temperature: "))


if unit == "C" or unit == "c" or unit == "celsius" or unit == "Celsius":
    print(f"The Temperature in Fahrenheit is : {round((temp * 9/5) + 32, 1)}")

elif unit == "F" or unit == "f" or unit == "fahrenheit" or unit == "Fahrenheit":
    print(f"The Temperature in Celsius is : {round((temp - 32) * 5 / 9, 1)}")

else:
    print(f"You enter the wrong Unit: {unit}")
