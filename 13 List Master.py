
# 1 Create a list of three groceries and print the list.
groceries = ["Milk", "Eggs", "Bread"]
print(groceries)

# 2 Add a new grocery item to the list and print the updated list.

new_item = input("Enter a new grocery item: ")
groceries.append(new_item)
print(groceries)

# 3. Print the total number of items in the list
# We use the len() function to count items in the list

total_items = len(groceries)
print(f"You have {total_items} items in your grocery list.")

# 4. Remove the first item from the list
# In Python, the first item is at index 0
removed_item = groceries.pop(0)
print(f"Removed {removed_item} from the list.")

# 5. Print the final, updated list
print(f"Your final grocery list is: {groceries}")
print(f"You have {len(groceries)} items in your grocery list.")


