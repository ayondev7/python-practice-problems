"""
Intermediate Python - Practice Problems
========================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- These concepts are essential for FastAPI and Django development

Master these patterns - you'll use them every day in Python backends!
"""

from functools import wraps
from typing import List, Dict, Optional, Callable, Any, TypeVar, Union
from contextlib import contextmanager
import time

# =============================================================================
# PROBLEM 1: Basic Decorators
# =============================================================================
"""
Create these decorators:

1. @log_call - prints function name and arguments before calling
2. @timing - prints how long the function took to execute
3. @debug - prints function name, args, and return value

Each decorator should:
- Preserve function metadata using @wraps
- Handle any function signature with *args and **kwargs

Test each decorator with sample functions.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: Decorator with Parameters
# =============================================================================
"""
Create these parameterized decorators:

1. @repeat(n) - calls the function n times, returns list of results
2. @retry(max_attempts, delay) - retries on exception
3. @cache_result(ttl_seconds) - caches result for ttl seconds
4. @validate_types(**type_map) - validates argument types

Examples:
@repeat(3)
def greet(name):
    return f"Hello, {name}!"
# Returns: ["Hello, John!", "Hello, John!", "Hello, John!"]

@validate_types(x=int, y=int)
def add(x, y):
    return x + y
# Raises TypeError if wrong types
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: Class Decorator
# =============================================================================
"""
Create a @dataclass_lite decorator that adds common methods to a class:

The decorator should:
1. Store field names from __init__ parameters
2. Add __repr__ method: "ClassName(field1=value1, field2=value2)"
3. Add __eq__ method: compare all fields
4. Add to_dict() method: return dict of all fields
5. Add from_dict(cls, data) class method: create instance from dict

Usage:
@dataclass_lite
class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

user = User("John", "john@test.com", 25)
print(repr(user))  # User(name='John', email='john@test.com', age=25)
print(user.to_dict())  # {'name': 'John', 'email': 'john@test.com', 'age': 25}
"""

# YOUR CODE HERE:
import inspect




# =============================================================================
# PROBLEM 4: Generators
# =============================================================================
"""
Create these generator functions:

1. countdown(n) - yields n, n-1, ..., 1, "Blast off!"
2. fibonacci(limit) - yields Fibonacci numbers up to limit
3. chunk_list(lst, size) - yields chunks of the list
4. read_in_batches(data, batch_size) - yields batches of items
5. flatten(nested_list) - yields items from arbitrarily nested lists

Also create generator expressions for:
- All squares of even numbers from 1-100
- All words longer than 5 characters from a sentence

Test with sample data.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 5: Custom Iterator
# =============================================================================
"""
Create a custom iterator class `DateRange` that:

- Takes start_date and end_date (as strings "YYYY-MM-DD")
- Iterates through each date in the range
- Each iteration yields a date object
- Supports len() to get number of days
- Supports 'in' operator to check if date is in range

Usage:
date_range = DateRange("2024-01-01", "2024-01-05")
for date in date_range:
    print(date)  # 2024-01-01, 2024-01-02, etc.

print(len(date_range))  # 5
print(date(2024, 1, 3) in date_range)  # True
"""

# YOUR CODE HERE:
from datetime import date, timedelta




# =============================================================================
# PROBLEM 6: Type Hints Practice
# =============================================================================
"""
Add proper type hints to these functions:

1. A function that takes a list of strings and returns a dict mapping 
   each string to its length

2. A function that takes an optional callback and data, applies callback 
   if provided, returns data

3. A generic function that takes a list and returns the first element 
   or a default value

4. A function that returns either a User dict or an error dict

5. A typed data class for an API response with:
   - success: bool
   - data: optional dict
   - errors: optional list of strings
   - status_code: int (literal 200, 400, 404, 500)

Use: List, Dict, Optional, Union, Callable, TypeVar, Literal, TypedDict
"""

# YOUR CODE HERE:
from typing import List, Dict, Optional, Callable, TypeVar, Union, Literal
from typing import TypedDict




# =============================================================================
# PROBLEM 7: Context Managers
# =============================================================================
"""
Create these context managers:

1. Class-based: DatabaseConnection
   - Prints "Connecting to database" on enter
   - Returns a mock connection object
   - Prints "Closing connection" on exit
   - Handles exceptions and prints error message

2. Decorator-based: @timed_block(name)
   - Times the code block
   - Prints "{name} took {seconds} seconds"

3. Decorator-based: @suppress_errors(*exceptions)
   - Suppresses specified exceptions
   - Returns None if exception occurred

4. Class-based: IndentedPrinter
   - Increases indent level inside the block
   - print_line(text) method prints with current indent

Usage:
with DatabaseConnection() as conn:
    conn.query("SELECT * FROM users")

with timed_block("Data processing"):
    process_data()

with suppress_errors(ValueError, KeyError):
    risky_operation()

printer = IndentedPrinter()
printer.print_line("Start")
with printer:
    printer.print_line("Level 1")
    with printer:
        printer.print_line("Level 2")
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 8: Comprehension Challenges
# =============================================================================
"""
Solve these using comprehensions (no regular loops):

1. Flatten a 2D matrix into a 1D list
   matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

2. Create a dict of {word: len(word)} for words longer than 3 chars
   sentence = "The quick brown fox jumps over the lazy dog"

3. Create a set of all unique characters (lowercase only) in a string
   text = "Hello World! 123"

4. Generate a dict mapping numbers 1-10 to their squares, but only for odd numbers

5. Invert a dictionary (swap keys and values)
   original = {"a": 1, "b": 2, "c": 3}

6. Create a nested dict from two lists
   keys = ["name", "age", "city"]
   values_list = [["John", 25, "NYC"], ["Jane", 30, "LA"]]
   # Result: [{"name": "John", "age": 25, "city": "NYC"}, ...]

7. Filter and transform in one comprehension
   data = [{"name": "John", "active": True}, {"name": "Jane", "active": False}]
   # Get uppercase names of active users only
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 9: Advanced Decorator - Route Handler
# =============================================================================
"""
Create a Flask/FastAPI-style routing system:

Create a Router class with decorators:
- @router.get(path)
- @router.post(path)
- @router.put(path)
- @router.delete(path)

Each route handler can have:
- @router.middleware(func) - runs before handler
- @router.validate(schema) - validates request body

The Router should:
- Store all routes
- Have a dispatch(method, path, request) method
- Support path parameters like /users/{id}

Usage:
router = Router()

@router.middleware
def log_request(request):
    print(f"Request: {request}")
    return request

@router.get("/users")
def get_users(request):
    return {"users": []}

@router.get("/users/{id}")
def get_user(request, id):
    return {"user": {"id": id}}

@router.post("/users")
@router.validate({"name": str, "email": str})
def create_user(request):
    return {"created": request["body"]}

response = router.dispatch("GET", "/users/123", {"headers": {}})
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: Generator Pipeline
# =============================================================================
"""
Create a data processing pipeline using generators:

1. read_data(source) - yields raw data items
2. filter_valid(items) - yields only valid items
3. transform(items) - transforms each item
4. batch(items, size) - groups into batches
5. process_batch(batches) - processes each batch, yields results

Create a Pipeline class that:
- Chains generators together
- Can add steps dynamically
- Can process data with pipeline.process(source)
- Tracks statistics (items processed, filtered, etc.)

Usage:
pipeline = Pipeline()
pipeline.add_step(filter_valid)
pipeline.add_step(transform)
pipeline.add_step(lambda items: batch(items, 10))
pipeline.add_step(process_batch)

results = list(pipeline.process(data_source))
print(pipeline.stats)
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS: Dependency Injection Container
# =============================================================================
"""
Create a simple dependency injection container:

class Container:
    - register(name, factory) - register a dependency factory
    - register_singleton(name, factory) - singleton dependency
    - resolve(name) - get dependency instance
    - inject(**deps) - decorator to inject dependencies

Usage:
container = Container()

container.register_singleton("db", lambda: DatabaseConnection())
container.register("user_service", lambda c: UserService(c.resolve("db")))

@container.inject(user_service="user_service")
def get_users(request, user_service):
    return user_service.get_all()

# Or manual resolution
service = container.resolve("user_service")
"""

# YOUR CODE HERE:




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Intermediate Python Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
