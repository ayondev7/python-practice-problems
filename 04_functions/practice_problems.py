"""
Functions - Practice Problems
=============================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- These problems simulate real-world function patterns used in Django/FastAPI

Think of these as utility functions and handlers you'd write in an Express app!
"""

# =============================================================================
# PROBLEM 1: Basic Functions
# =============================================================================
"""
Create the following functions:

1. greet(name) - returns "Hello, {name}!"
2. get_full_name(first, last) - returns "first last"
3. calculate_area(length, width) - returns the area of a rectangle
4. is_even(number) - returns True if even, False if odd
5. get_initials(first_name, last_name) - returns "F.L." (first letter of each)

Test all functions with print statements.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: Default Parameters
# =============================================================================
"""
Create a function `create_response` that simulates an API response:

Parameters:
- data (required): The response data
- status (default: "success")
- code (default: 200)
- message (default: None)

Returns a dictionary like:
{
    "status": "success",
    "code": 200,
    "message": "...",  # Only include if message is not None
    "data": {...}
}

Test with:
- create_response({"user": "John"})
- create_response({"error": "Not found"}, status="error", code=404, message="User not found")
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: Multiple Return Values
# =============================================================================
"""
Create a function `analyze_numbers(numbers)` that takes a list of numbers and returns:
- count: total count of numbers
- total: sum of all numbers
- average: average of all numbers
- minimum: smallest number
- maximum: largest number

Return all values as a tuple and also as a dictionary.

Test with: [10, 20, 30, 40, 50, 5, 95]
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 4: *args Practice
# =============================================================================
"""
Create these functions using *args:

1. sum_all(*args) - returns sum of all arguments
2. average(*args) - returns average of all arguments
3. find_max(*args) - returns the maximum value (don't use built-in max)
4. concat_strings(*args, separator=" ") - joins all strings with separator

Test each function with various numbers of arguments.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 5: **kwargs Practice
# =============================================================================
"""
Create a function `build_query_string(**kwargs)` that:
- Takes any number of keyword arguments
- Returns a URL query string

Example:
build_query_string(name="John", age=25, city="NYC")
Returns: "?name=John&age=25&city=NYC"

Also create `build_user(**kwargs)` that:
- Requires 'username' and 'email' keys
- Returns a user dict with provided fields
- Adds 'created_at' automatically (use "2024-01-01" for testing)
- Raises ValueError if required fields are missing
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 6: Lambda Functions
# =============================================================================
"""
Use lambda functions to:

1. Create a lambda that doubles a number
2. Create a lambda that checks if a string is longer than 5 characters
3. Use map() with lambda to convert temperatures from Celsius to Fahrenheit
   Formula: F = C * 9/5 + 32
   Input: [0, 10, 20, 30, 40]
4. Use filter() with lambda to get only positive numbers from: [-5, 3, -1, 8, -2, 9, 0]
5. Use sorted() with lambda to sort this list of tuples by the second element:
   [("a", 3), ("b", 1), ("c", 2)]

Print all results.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 7: Higher-Order Functions
# =============================================================================
"""
Create these higher-order functions:

1. apply_to_all(func, items) - applies func to each item, returns list
   Example: apply_to_all(str.upper, ["hello", "world"]) -> ["HELLO", "WORLD"]

2. filter_by(func, items) - returns items where func returns True
   Example: filter_by(lambda x: x > 0, [-1, 2, -3, 4]) -> [2, 4]

3. create_multiplier(n) - returns a function that multiplies by n
   Example: double = create_multiplier(2); double(5) -> 10

4. compose(f, g) - returns a function that applies g first, then f
   Example: compose(str, lambda x: x*2)(5) -> "10"

Test all functions.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 8: Closure Practice
# =============================================================================
"""
Create these using closures:

1. make_counter() - returns a function that increments and returns a count
   counter = make_counter()
   counter() -> 1
   counter() -> 2

2. make_accumulator(initial=0) - returns a function that adds to a running total
   acc = make_accumulator(10)
   acc(5) -> 15
   acc(3) -> 18

3. make_limiter(max_calls) - returns a function that only works max_calls times
   limited = make_limiter(3)
   limited("hello") -> "hello"
   limited("world") -> "world"
   limited("!") -> "!"
   limited("more") -> "Limit reached!"

Test all closures.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 9: API Response Builder
# =============================================================================
"""
Create a set of functions that work together like a response builder:

1. success_response(data, message=None) - creates a success response
2. error_response(message, code=400, errors=None) - creates an error response
3. paginated_response(items, page, per_page, total) - creates a paginated response

Response format:
{
    "success": True/False,
    "code": 200/400/etc,
    "message": "...",
    "data": {...},
    "pagination": {  # Only for paginated
        "page": 1,
        "per_page": 10,
        "total": 100,
        "pages": 10
    }
}

Test with realistic data.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: Request Validator
# =============================================================================
"""
Create a request validation system (like Zod or Joi in Express):

1. validate_required(data, fields) - returns (is_valid, errors)
   Checks if all required fields are present and not empty

2. validate_types(data, type_map) - returns (is_valid, errors)
   type_map example: {"age": int, "name": str, "active": bool}

3. validate_range(value, min_val=None, max_val=None) - returns (is_valid, error)
   Checks if value is within range

4. validate_request(data, schema) - combines all validations
   schema = {
       "required": ["username", "email"],
       "types": {"username": str, "email": str, "age": int},
       "ranges": {"age": (18, 100)}
   }

Test with valid and invalid data.
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS: Function Decorator (Simple)
# =============================================================================
"""
Create a simple decorator `timing` that:
- Measures how long a function takes to execute
- Prints the execution time
- Returns the function's result

Usage:
@timing
def slow_function():
    import time
    time.sleep(0.1)
    return "Done!"

result = slow_function()
# Should print: "slow_function took 0.10 seconds"
# result should be "Done!"

Hint: import time, use time.time() to get current time
"""

# YOUR CODE HERE:
import time




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Functions Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
