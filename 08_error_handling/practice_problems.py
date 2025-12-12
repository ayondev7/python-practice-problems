"""
Error Handling - Practice Problems
===================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- Focus on proper exception handling, not just making code work

Think of these as error handling patterns you'd use in Express middleware!
"""

# =============================================================================
# PROBLEM 1: Basic Exception Handling
# =============================================================================
"""
Create a function `safe_divide(a, b)` that:
1. Returns a/b if possible
2. Handles ZeroDivisionError - return None and print "Cannot divide by zero"
3. Handles TypeError - return None and print "Both arguments must be numbers"
4. Uses else to print "Division successful" when it works
5. Uses finally to print "Division operation completed"

Test with:
- safe_divide(10, 2)    # Should work
- safe_divide(10, 0)    # ZeroDivisionError
- safe_divide("10", 2)  # TypeError
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: Multiple Exception Types
# =============================================================================
"""
Create a function `process_user_data(data)` that:
- Expects a dictionary with "name" (str), "age" (int), "email" (str)
- Handles KeyError if any required field is missing
- Handles TypeError if data is not a dictionary
- Handles ValueError if age is not a valid integer or is negative

Return a formatted string: "Name: X, Age: X, Email: X"
Or an error message describing what went wrong.

Test with various valid and invalid inputs.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: File Operations with Error Handling
# =============================================================================
"""
Create a function `safe_read_json(filepath)` that:
1. Attempts to read and parse a JSON file
2. Handles FileNotFoundError - return None
3. Handles json.JSONDecodeError - return None
4. Handles PermissionError - return None
5. Logs all errors with appropriate messages
6. Returns the parsed data on success

Also create `safe_write_json(filepath, data)` with similar error handling.

Test with existing and non-existing files.
"""

# YOUR CODE HERE:
import json




# =============================================================================
# PROBLEM 4: Custom Exceptions
# =============================================================================
"""
Create a user registration system with custom exceptions:

Exceptions to create:
- RegistrationError (base class)
- UsernameError(RegistrationError) - for username issues
- EmailError(RegistrationError) - for email issues
- PasswordError(RegistrationError) - for password issues

Each exception should store:
- message
- field name
- provided value

Create function `register_user(username, email, password)` that:
- Validates username (3-20 chars, alphanumeric)
- Validates email (must contain @ and .)
- Validates password (min 8 chars, must have number)
- Raises appropriate exception on failure
- Returns user dict on success

Test with various inputs.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 5: Exception Chaining
# =============================================================================
"""
Create a data processing pipeline with exception chaining:

1. fetch_data(source) - simulates fetching data, can raise ConnectionError
2. parse_data(raw_data) - parses data, can raise ValueError
3. validate_data(parsed_data) - validates, can raise ValidationError
4. process_pipeline(source) - calls all three, chains exceptions properly

When an error occurs in the pipeline:
- Chain the original exception using `from`
- Add context about which step failed
- The final exception should preserve the full chain

Test and show the complete traceback.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 6: API Error Handler Class
# =============================================================================
"""
Create an API error handling system:

Base class: APIError
- status_code (default 500)
- message
- errors (list of error details)
- to_dict() method

Subclasses:
- BadRequestError (400)
- UnauthorizedError (401)
- ForbiddenError (403)
- NotFoundError (404)
- ValidationError (422) - accepts list of field errors
- ServerError (500)

Create a decorator `@handle_errors` that:
- Wraps a function
- Catches APIError and returns its to_dict()
- Catches other exceptions and returns a generic error

Test with functions that raise different errors.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 7: Retry Mechanism
# =============================================================================
"""
Create a retry decorator for handling transient failures:

@retry(max_attempts=3, delay=1, exceptions=(ConnectionError, TimeoutError))
def unreliable_api_call():
    ...

The decorator should:
1. Call the function
2. If it raises one of the specified exceptions, wait and retry
3. After max_attempts, raise the last exception
4. Log each retry attempt
5. Return the result if successful

Also create a simulated unreliable function to test with.
"""

# YOUR CODE HERE:
import time
import random




# =============================================================================
# PROBLEM 8: Context Manager for Error Handling
# =============================================================================
"""
Create a context manager class `ErrorBoundary` that:
- Catches exceptions within the block
- Logs them with timestamp
- Optionally re-raises or suppresses them
- Provides a fallback value

Usage:
with ErrorBoundary(fallback="default", reraise=False) as eb:
    result = risky_operation()
    
if eb.error:
    print(f"Error occurred: {eb.error}")
else:
    print(f"Result: {eb.result}")

Also create it using @contextmanager decorator.
"""

# YOUR CODE HERE:
from contextlib import contextmanager
from datetime import datetime




# =============================================================================
# PROBLEM 9: Validation Framework
# =============================================================================
"""
Create a validation framework with detailed error reporting:

class ValidationResult:
    - is_valid: bool
    - errors: list of {field, rule, message}
    - add_error(field, rule, message)

class Validator:
    - rules: dict mapping field names to list of rule functions
    - add_rule(field, rule_func, message)
    - validate(data) -> ValidationResult

Built-in rule functions:
- required() - field must exist and not be empty
- min_length(n) - string must be at least n chars
- max_length(n) - string must be at most n chars
- email() - must be valid email format
- number_range(min, max) - number must be in range

Usage:
validator = Validator()
validator.add_rule("username", required(), "Username is required")
validator.add_rule("username", min_length(3), "Username must be at least 3 chars")
validator.add_rule("email", email(), "Invalid email format")

result = validator.validate({"username": "ab", "email": "invalid"})
if not result.is_valid:
    for error in result.errors:
        print(f"{error['field']}: {error['message']}")
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: Error Recovery System
# =============================================================================
"""
Create an error recovery system for batch processing:

class BatchProcessor:
    - process_item(item) - processes single item
    - process_batch(items, on_error="skip") - processes all items
    
on_error options:
- "skip": Skip failed items, continue processing
- "stop": Stop on first error
- "collect": Collect all errors and raise at end
- "retry": Retry failed items once

The batch result should include:
- successful: list of successful results
- failed: list of {item, error} for failures
- total, success_count, failure_count

Create a sample processing function that randomly fails.
Test all on_error modes.
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS: Exception Middleware Chain
# =============================================================================
"""
Create a middleware-style exception handling chain (like Express):

class ExceptionMiddleware:
    - handle(exception, context) -> handled (bool)

class ExceptionHandler:
    - middlewares: list
    - use(middleware)
    - handle(exception, context) -> result

Middlewares:
1. LoggingMiddleware - logs all exceptions
2. ValidationMiddleware - handles validation errors
3. DatabaseMiddleware - handles database errors
4. FallbackMiddleware - handles anything else

Each middleware can:
- Handle the exception and return a response
- Pass to next middleware
- Transform the exception

Usage:
handler = ExceptionHandler()
handler.use(LoggingMiddleware())
handler.use(ValidationMiddleware())
handler.use(DatabaseMiddleware())
handler.use(FallbackMiddleware())

result = handler.handle(some_exception, {"request_id": "123"})
"""

# YOUR CODE HERE:




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Error Handling Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
