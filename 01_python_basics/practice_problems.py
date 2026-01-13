"""
Python Basics - Practice Problems
=================================

Instructions:
- Solve each problem in the space provided below each question
- Run this file to test your solutions: python practice_problems.py
- Each problem builds on what you learned in lessons.md

Coming from Express/Node.js, think of this as your first Python playground!
"""

# =============================================================================
# PROBLEM 1: Variable Declaration
# =============================================================================
"""
Create the following variables:
- A string variable called 'name' with your name
- An integer variable called 'age' with your age
- A float variable called 'height' in meters (e.g., 1.75)
- A boolean variable called 'is_developer' set to True
- A variable called 'favorite_framework' set to None

Then print all of them using an f-string in this format:
"Hi, I'm [name], [age] years old, [height]m tall. Developer: [is_developer]. Favorite framework: [favorite_framework]"
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: Type Conversion
# =============================================================================
"""
Given the following variables, convert them to the specified types and print:
- Convert '42' (string) to integer
- Convert 3.14159 (float) to integer
- Convert 100 (integer) to string
- Convert '19.99' (string) to float

Print each converted value AND its type using type()
Example output: "42 is of type <class 'int'>"
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: Arithmetic Operations
# =============================================================================
"""
Given two numbers a = 17 and b = 5, calculate and print:
1. Sum
2. Difference  
3. Product
4. Division (regular)
5. Floor division
6. Modulo (remainder)
7. Exponentiation (a to the power of b)

Format: "Operation: result" (e.g., "Sum: 22")
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 4: Comparison Operators
# =============================================================================
"""
Create two variables: x = 10, y = 10.0

Use comparison operators to check and print:
1. Are they equal? (==)
2. Are they the same object? (is)
3. Are they both the same type?

This teaches you the difference between == and is (similar to == vs === in JS)
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 5: Logical Operators
# =============================================================================
"""
A user can access premium content if:
- They are a subscriber (is_subscriber = True) AND their subscription is active (is_active = True)
OR
- They are an admin (is_admin = True)

Given:
is_subscriber = True
is_active = False
is_admin = False

Write the condition and print whether they can access premium content.
Try different combinations!
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 6: String Manipulation
# =============================================================================
"""
Given the string: email = "  JOHN.DOE@EXAMPLE.COM  "

1. Remove whitespace from both ends
2. Convert to lowercase
3. Extract the username (everything before @)
4. Extract the domain (everything after @)
5. Print: "Username: john.doe, Domain: example.com"
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 7: String Slicing
# =============================================================================
"""
Given the string: text = "Python is awesome!"

Using ONLY slicing (no methods), extract and print:
1. First 6 characters ("Python")
2. Last 8 characters ("awesome!")
3. Every other character
4. The string reversed
5. Characters from index 7 to 9 ("is")
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 8: User Input Calculator
# =============================================================================
"""
Create a simple calculator that:
1. Asks the user for two numbers
2. Asks what operation they want (+, -, *, /)
3. Performs the calculation and prints the result

Handle the case where division by zero might occur!

Example:
Enter first number: 10
Enter second number: 5
Enter operation (+, -, *, /): +
Result: 10 + 5 = 15
"""

# YOUR CODE HERE (uncomment when ready to test):




# =============================================================================
# PROBLEM 9: f-string Formatting
# =============================================================================
"""
Create a receipt printer using f-strings.

Given:
item_name = "Mechanical Keyboard"
quantity = 2
price_per_unit = 149.99
tax_rate = 0.08

Calculate and print a formatted receipt:
- Item name and quantity
- Price per unit (formatted to 2 decimal places)
- Subtotal
- Tax amount
- Total

Make it look nice with alignment!
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: String Methods Challenge
# =============================================================================
"""
You're building a username validator (like in Express middleware!).

Given a raw input: raw_username = "  JohnDoe_123  "

Write code that:
1. Strips whitespace
2. Converts to lowercase
3. Checks if it's alphanumeric (only letters, numbers, and underscores)
   Hint: Replace underscores temporarily to check
4. Checks if length is between 3 and 20 characters
5. Checks if it starts with a letter

Print "Valid username: [processed_username]" or list what's wrong.
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS PROBLEM: Temperature Converter
# =============================================================================
"""
Create a temperature converter that:
1. Asks the user for a temperature value
2. Asks what unit it's in (C for Celsius, F for Fahrenheit)
3. Converts it to the other unit
4. Prints both values formatted to 1 decimal place

Formulas:
- Celsius to Fahrenheit: (C × 9/5) + 32
- Fahrenheit to Celsius: (F - 32) × 5/9

Example:
Enter temperature: 100
Enter unit (C/F): C
100.0°C = 212.0°F
"""

# Problem 1:
# name = "John Doe"
# age = 25
# height = 1.75
# is_developer = True
# favorite_framework = None
# print(f"Hi, I'm {name}, {age} years old, {height}m tall. Developer: {is_developer}. Favorite framework: {favorite_framework}")

# Problem 2:
# string_num = '42'
# float_num = 3.14159
# int_num = 100
# string_float = '19.99'
# print(f"{int(string_num)} is of type {type(int(string_num))}")
# print(f"{int(float_num)} is of type {type(int(float_num))}")
# print(f"{str(int_num)} is of type {type(str(int_num))}")
# print(f"{float(string_float)} is of type {type(float(string_float))}")

# Problem 3:
# a = 17
# b = 5
# print(f"Sum: {a + b}")
# print(f"Difference: {a - b}")
# print(f"Product: {a * b}")
# print(f"Division: {a / b}")
# print(f"Floor division: {a // b}")
# print(f"Modulo: {a % b}")
# print(f"Exponentiation: {a ** b}")

# Problem 4:
# x = 10
# y = 10.0
# print(f"Are they equal? {x == y}")
# print(f"Are they the same object? {x is y}")
# print(f"Are they both the same type? {type(x) == type(y)}")

# Problem 5:
# is_subscriber = True
# is_active = False
# is_admin = False
# can_access = (is_subscriber and is_active) or is_admin
# print(f"Can access premium content: {can_access}")

# Problem 6:
# email = "  JOHN.DOE@EXAMPLE.COM  "
# cleaned = email.strip().lower()
# username = cleaned.split('@')[0]
# domain = cleaned.split('@')[1]
# print(f"Username: {username}, Domain: {domain}")

# Problem 7:
# text = "Python is awesome!"
# print(f"First 6: {text[:6]}")
# print(f"Last 8: {text[-8:]}")
# print(f"Every other: {text[::2]}")
# print(f"Reversed: {text[::-1]}")
# print(f"7 to 9: {text[7:10]}")

# Problem 8:
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# op = input("Enter operation (+, -, *, /): ")
# if op == '+':
#     result = num1 + num2
# elif op == '-':
#     result = num1 - num2
# elif op == '*':
#     result = num1 * num2
# elif op == '/':
#     if num2 != 0:
#         result = num1 / num2
#     else:
#         result = "Division by zero"
# else:
#     result = "Invalid operation"
# print(f"Result: {num1} {op} {num2} = {result}")

# Problem 9:
# item_name = "Mechanical Keyboard"
# quantity = 2
# price_per_unit = 149.99
# tax_rate = 0.08
# subtotal = quantity * price_per_unit
# tax = subtotal * tax_rate
# total = subtotal + tax
# print(f"Item: {item_name} x{quantity}")
# print(f"Price per unit: ${price_per_unit:.2f}")
# print(f"Subtotal: ${subtotal:.2f}")
# print(f"Tax: ${tax:.2f}")
# print(f"Total: ${total:.2f}")

# Problem 10:
# raw_username = "  JohnDoe_123  "
# processed = raw_username.strip().lower()
# temp = processed.replace('_', '')
# is_alnum = temp.isalnum()
# length_ok = 3 <= len(processed) <= 20
# starts_letter = processed[0].isalpha()
# if is_alnum and length_ok and starts_letter:
#     print(f"Valid username: {processed}")
# else:
#     issues = []
#     if not is_alnum:
#         issues.append("not alphanumeric")
#     if not length_ok:
#         issues.append("length not between 3 and 20")
#     if not starts_letter:
#         issues.append("does not start with a letter")
#     print(f"Invalid: {', '.join(issues)}")

# Bonus:
# temp = float(input("Enter temperature: "))
# unit = input("Enter unit (C/F): ").upper()
# if unit == 'C':
#     f = (temp * 9/5) + 32
#     print(f"{temp:.1f}°C = {f:.1f}°F")
# elif unit == 'F':
#     c = (temp - 32) * 5/9
#     print(f"{temp:.1f}°F = {c:.1f}°C")
# else:
#     print("Invalid unit")


# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Python Basics Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
