# Indexing = accesing elements of a squence using [] (indexing operator)
#                  [start : end : step]

credit_number = "1234-5678-9012-3456"

# Accesing the digit
first_digit = credit_number[0]
last_digit = credit_number[-1]
print(f"First digit: {first_digit}")
print(f"Last digit: {last_digit}")

# Accesing the first 4 digits
first_four_digits = credit_number[0:4]
last_four_digits = credit_number[-4:]
print(f"{first_four_digits}-XXXX-XXXX-XXXX")
print(f"XXXX-XXXX-XXXX-{last_four_digits}")

# Step in indexing
every_second_digit = credit_number[::2]
every_fourth_digit = credit_number[::4]

print(f"Every second Digit: {every_second_digit}")
print(f"Every fourth Digit: {every_fourth_digit}")
