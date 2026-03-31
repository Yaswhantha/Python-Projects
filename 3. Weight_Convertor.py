# Weight Convertor

weight = float(input("Enter the weight: "))
unit = input("Enter the unit (K / L): ")

while unit not in ["K", "L"]:
    print(f"You enter the wrong unit: {unit}")
    unit = input("Enter the unit (K / L): ")

if unit == "L" or unit == "l":
    print(f"The weight in lbs is: {round(weight * 2.20462, 3)}")
elif unit == "K" or unit == "k":
    print(f"The weight in Kgs is: {round(weight / 2.20462, 3)}")



