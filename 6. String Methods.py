# String Methods
# String methods are built-in functions that allow you to manipulate and work with strings in Python. Here are some commonly used string methods:
# 1. `upper()`: Converts all characters in a string to uppercase.
# 2. `lower()`: Converts all characters in a string to lowercase.
# 3. `capitalize()`: Capitalizes the first character of a string and converts the rest to lowercase.
# 4. `title()`: Capitalizes the first character of each word in a string.
# 5. `strip()`: Removes leading and trailing whitespace from a string.
# 6. `replace(old, new)`: Replaces occurrences of a specified substring with another substring.
# 7. `split(separator)`: Splits a string into a list of substrings based on a specified separator.
# 8. `join(iterable)`: Joins elements of an iterable (like a list) into a single string, using the string as a separator.
# 9. `find(substring)`: Returns the lowest index of the substring if it is found in the string, otherwise returns -1.
# 10. `count(substring)`: Returns the number of occurrences of a substring in the string.
# Example usage of string methods

# Example 1
name = input("Enter your name: ")
upper_name = name.upper()
print(f"Your Name is : {upper_name}")

# Example 2
gmail = input("Enter your Gmail: ")
lower_gmail = gmail.lower()
print(f"Your Gmail is : {lower_gmail}")

# Example 3
Last_name = input("Enter your Last Name: ")
capitalized_Last_name = Last_name.capitalize()
print(f"Your Last Name is : {capitalized_Last_name}")

# Example 4
full_name = input("Enter your Full Name (2 words): ")
title_full_name = full_name.title()
print(f"Your Full Name is : {title_full_name}")

# Example 5
email = input("Enter your Email: ")
stripped_email = email.strip()
print(f"Your Email is : {stripped_email}")

# Example 6
sentence = input("Enter a sentence: ")
old_word = input("Enter the word you want to replace: ")
new_word = input("Enter the new word: ")
replaced_sentence = sentence.replace(old_word, new_word)
print(f"Updated Sentence: {replaced_sentence}")

# Example 7
csv_data = input("Enter comma-separated values: ")
data_list = csv_data.split(",")
print(f"List of values: {data_list}")

# Example 8
words = ["Hello", "World", "Python"]
joined_string = " ".join(words)
print(f"Joined String: {joined_string}")

# Example 9
text = input("Enter a text: ")
substring = input("Enter a substring to find: ")
index = text.find(substring)
if index != -1:
    print(f"Substring found at index: {index}")
else:
    print("Substring not found.")

# Example 10
paragraph = input("Enter a paragraph: ")
word_to_count = input("Enter a word to count: ")
count = paragraph.count(word_to_count)
print(f"The word '{word_to_count}' occurs {count} times in the paragraph.")







# Exercise: String Methods
# 1. Write a program that takes a user's input and prints it in uppercase, lowercase
#    and title case.
# 2. Write a program that takes a user's email address and removes any leading or
#    trailing whitespace.
# 3. Write a program that takes a sentence and replaces all occurrences of a specific
#    word with another word.
# 4. Write a program that takes a comma-separated string and converts it into a list
#    of values.
# 5. Write a program that takes a list of words and joins them into a single string
#    with spaces in between.

user_input = input("Enter Your name: ")

uppercase = user_input.upper()
lowercase = user_input.lower()
titlecase = user_input.title()

print(f"Uppercase: {uppercase}")
print(f"Lowercase: {lowercase}")
print(f"Titlecase: {titlecase}")

email = input("Enter your email address: ")
stripped_email = email.strip()
print(f"Original Email: {email}")
print(f"Stripped Email: {stripped_email}")
