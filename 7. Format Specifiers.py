# Format specifiers = {Values:Flags} format a value based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate 3 spaces and fill with 0s
# :< = left align
# :> = right align
# :^ = center align
# , = comma as a thousand separator
# % = percentage (multiply by 100 and add % sign)
# :+ = show the sign of a number (positive or negative)
# := = place the sign to the leftmost position
# : = use a space to indicate positive numbers and a minus sign for negative numbers
# :, = comma separator

num1 = 123456789.987654321
num2 = -123456789.987654321
num3 = 0.123456789

print(f"number 1 is: {num1:%}")
print(f"number 2 is: {num2:%}")
print(f"number 3 is: {num3:%}")
