"""
Control Flow - Practice Problems
================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- These problems simulate real backend scenarios you'll encounter in Django/FastAPI

Coming from Express, you'll recognize many of these patterns!
"""

# =============================================================================
# PROBLEM 1: Grade Calculator
# =============================================================================
"""
Create a grade calculator that:
- Takes a numerical score (0-100)
- Returns the letter grade:
  * 90-100: "A"
  * 80-89: "B"
  * 70-79: "C"
  * 60-69: "D"
  * Below 60: "F"

Also print whether it's a passing grade (D or above) or failing.

Test with: 95, 82, 71, 65, 45
"""

# YOUR CODE HERE:
score = input("Enter your score")

def calculateGrade(score):
    if score >=90 and score <=100:
    return "A"
    elif score >=80 and score <90:
        return "B"
    elif score >=70 and score <80:
        return "C"
    elif score >=60 and score <70:
        return "D"
    elif score <60:
        return "F"
    else:
        return "Invalid Score"

grade = calculateGrade(int(score))
print(f"Your grade is: {grade}")




# =============================================================================
# PROBLEM 2: FizzBuzz (Classic!)
# =============================================================================
"""
Print numbers from 1 to 30, but:
- For multiples of 3, print "Fizz" instead
- For multiples of 5, print "Buzz" instead
- For multiples of both 3 and 5, print "FizzBuzz"

Example output: 1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz...
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: Number Guessing Game
# =============================================================================
"""
Create a number guessing game:
1. Set a secret number (e.g., 7)
2. Give the user 5 attempts to guess
3. After each wrong guess, tell them if they should go "higher" or "lower"
4. Track and display the number of attempts used
5. Use break when they guess correctly

Hint: Use a while loop with a counter, or for loop with range(5)
"""

# YOUR CODE HERE (uncomment when ready to test):
# secret_number = 7




# =============================================================================
# PROBLEM 4: User Authentication Check
# =============================================================================
"""
Simulate a middleware authentication check (like in Express).

Given:
user = {
    "id": 1,
    "username": "john_doe",
    "role": "moderator",
    "is_active": True,
    "is_banned": False,
    "email_verified": True
}

Check access to different routes:
1. Public route: Everyone can access
2. Protected route: Must be active AND not banned
3. Admin route: Must be admin role
4. Moderator route: Must be admin OR moderator role
5. Verified route: Must be email_verified AND active

Print the access status for each route.
"""

# YOUR CODE HERE:
user = {
    "id": 1,
    "username": "john_doe",
    "role": "moderator",
    "is_active": True,
    "is_banned": False,
    "email_verified": True
}




# =============================================================================
# PROBLEM 5: List Comprehension - Data Transformation
# =============================================================================
"""
You have raw data from an API:

products = [
    {"name": "Laptop", "price": 999.99, "in_stock": True},
    {"name": "Mouse", "price": 29.99, "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "in_stock": False},
    {"name": "Monitor", "price": 299.99, "in_stock": True},
    {"name": "Webcam", "price": 89.99, "in_stock": False},
]

Using list comprehensions, create:
1. A list of all product names
2. A list of products that are in stock
3. A list of prices increased by 10%
4. A list of product names that are in stock AND cost less than $100
5. A dictionary mapping product names to their prices
"""

# YOUR CODE HERE:
products = [
    {"name": "Laptop", "price": 999.99, "in_stock": True},
    {"name": "Mouse", "price": 29.99, "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "in_stock": False},
    {"name": "Monitor", "price": 299.99, "in_stock": True},
    {"name": "Webcam", "price": 89.99, "in_stock": False},
]




# =============================================================================
# PROBLEM 6: Password Validator
# =============================================================================
"""
Create a password validator that checks:
1. At least 8 characters long
2. Contains at least one uppercase letter
3. Contains at least one lowercase letter
4. Contains at least one digit
5. Contains at least one special character (!@#$%^&*)

For each requirement not met, add an error message to a list.
Print "Password valid!" or list all the errors.

Test passwords: "short", "alllowercase", "ALLUPPERCASE", "NoDigits!", "Valid1Pass!"
"""

# YOUR CODE HERE:
password = "Valid1Pass!"




# =============================================================================
# PROBLEM 7: Prime Number Checker
# =============================================================================
"""
Write code that:
1. Asks for a number n
2. Prints all prime numbers from 2 to n
3. Count how many primes were found

A prime number is only divisible by 1 and itself.
Hint: Use nested loops and the else clause with for loops!

Test with n = 50
"""

# YOUR CODE HERE:
n = 50




# =============================================================================
# PROBLEM 8: Shopping Cart Calculator
# =============================================================================
"""
You're building an e-commerce backend. Calculate the total with discounts.

cart = [
    {"item": "Shirt", "price": 25.00, "quantity": 2},
    {"item": "Pants", "price": 45.00, "quantity": 1},
    {"item": "Socks", "price": 5.00, "quantity": 4},
    {"item": "Hat", "price": 15.00, "quantity": 1},
]

Rules:
- If quantity > 2 for an item, apply 10% discount to that item
- If total before discount > $100, apply additional 5% to final total
- Show itemized receipt with original and discounted prices
- Show subtotal, any additional discounts, and final total
"""

# YOUR CODE HERE:
cart = [
    {"item": "Shirt", "price": 25.00, "quantity": 2},
    {"item": "Pants", "price": 45.00, "quantity": 1},
    {"item": "Socks", "price": 5.00, "quantity": 4},
    {"item": "Hat", "price": 15.00, "quantity": 1},
]




# =============================================================================
# PROBLEM 9: Data Filtering Pipeline
# =============================================================================
"""
Simulate a data processing pipeline (like filtering in MongoDB/Prisma queries).

users = [
    {"name": "Alice", "age": 28, "city": "NYC", "premium": True},
    {"name": "Bob", "age": 34, "city": "LA", "premium": False},
    {"name": "Charlie", "age": 22, "city": "NYC", "premium": True},
    {"name": "Diana", "age": 45, "city": "Chicago", "premium": True},
    {"name": "Eve", "age": 31, "city": "NYC", "premium": False},
    {"name": "Frank", "age": 27, "city": "LA", "premium": True},
]

Create filters using comprehensions:
1. Users from NYC
2. Premium users only
3. Users aged 25-35
4. Premium users from NYC aged 25-35 (combine all filters)
5. Create a new list with users having a "status" field:
   - "young" if age < 30
   - "middle" if 30 <= age < 40
   - "senior" if age >= 40
"""

# YOUR CODE HERE:
users = [
    {"name": "Alice", "age": 28, "city": "NYC", "premium": True},
    {"name": "Bob", "age": 34, "city": "LA", "premium": False},
    {"name": "Charlie", "age": 22, "city": "NYC", "premium": True},
    {"name": "Diana", "age": 45, "city": "Chicago", "premium": True},
    {"name": "Eve", "age": 31, "city": "NYC", "premium": False},
    {"name": "Frank", "age": 27, "city": "LA", "premium": True},
]




# =============================================================================
# PROBLEM 10: Menu-Driven CRUD Simulator
# =============================================================================
"""
Create a simple menu-driven program that simulates CRUD operations.

Features:
- View all items (Read)
- Add an item (Create)
- Update an item by index (Update)
- Delete an item by index (Delete)
- Search for an item (contains search)
- Exit

Start with: items = ["Apple", "Banana", "Cherry"]

Use a while True loop with break for exit.
Handle invalid inputs gracefully (continue to skip invalid choices).

This is exactly like building a simple Express API router!
"""

# YOUR CODE HERE (uncomment when ready to test):
# items = ["Apple", "Banana", "Cherry"]




# =============================================================================
# BONUS: Pattern Printing
# =============================================================================
"""
Print the following patterns using nested loops:

Pattern 1 (Right Triangle):
*
**
***
****
*****

Pattern 2 (Inverted Triangle):
*****
****
***
**
*

Pattern 3 (Pyramid):
    *
   ***
  *****
 *******
*********

Hint: Think about spaces and stars for each row
"""

# YOUR CODE HERE:




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Control Flow Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
