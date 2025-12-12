"""
Modules & Packages - Practice Problems
======================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- Some problems require creating additional files in this folder

Think of these as organizing code like you would in an Express project!
"""

# =============================================================================
# PROBLEM 1: Using the os Module
# =============================================================================
"""
Using the os module:

1. Print the current working directory
2. List all files and folders in the current directory
3. Check if a file called "test_file.txt" exists, if not create it
4. Create a nested folder structure: "temp/data/logs"
5. Get the value of the PATH environment variable
6. Set a new environment variable MY_APP_NAME = "PythonLearning"

Note: Clean up (delete) any files/folders you create at the end
"""

# YOUR CODE HERE:
import os




# =============================================================================
# PROBLEM 2: Working with datetime
# =============================================================================
"""
Using the datetime module:

1. Get the current date and time, print in format "January 15, 2024 at 02:30 PM"
2. Parse this string into a datetime: "2024-12-25 10:30:00"
3. Calculate how many days until the next New Year (Jan 1, 2025)
4. Create a function that returns "morning", "afternoon", "evening", "night" 
   based on the current hour
5. Generate a list of dates for the next 7 days
6. Calculate the difference between two dates in hours, minutes, and seconds
"""

# YOUR CODE HERE:
from datetime import datetime, date, timedelta




# =============================================================================
# PROBLEM 3: Using the json Module
# =============================================================================
"""
Using the json module:

1. Create a Python dict representing a user profile with nested data
2. Convert it to a JSON string with indentation
3. Parse a JSON string back to Python dict
4. Handle a JSON string with invalid data (try/except)
5. Create a function that safely loads JSON with a default value
6. Demonstrate the difference between json.dumps and json.dump

User profile should include:
- name, email, age
- address (nested: street, city, country)
- hobbies (list)
- settings (nested: theme, notifications)
"""

# YOUR CODE HERE:
import json




# =============================================================================
# PROBLEM 4: Regular Expressions (re module)
# =============================================================================
"""
Using the re module, create these validation/extraction functions:

1. validate_email(email) - returns True if valid email format
2. validate_phone(phone) - validates format: (123) 456-7890 or 123-456-7890
3. extract_hashtags(text) - returns list of hashtags from text
4. extract_urls(text) - returns list of URLs from text
5. mask_credit_card(number) - returns "****-****-****-1234" format
6. parse_log_line(line) - extracts timestamp, level, message from:
   "[2024-01-15 10:30:45] ERROR: Something went wrong"

Test all functions with sample data.
"""

# YOUR CODE HERE:
import re




# =============================================================================
# PROBLEM 5: Using collections Module
# =============================================================================
"""
Using the collections module:

1. Count word frequency in a text (use Counter)
2. Find the 3 most common words
3. Create a defaultdict that automatically creates empty lists
4. Use defaultdict to group items by category
5. Create a namedtuple for representing a Point with x, y, z coordinates
6. Use OrderedDict to maintain insertion order (demo with Python < 3.7 mindset)

Sample text:
"Python is great. Python is powerful. Python is easy to learn. 
I love Python programming. Programming in Python is fun."
"""

# YOUR CODE HERE:
from collections import Counter, defaultdict, namedtuple, OrderedDict




# =============================================================================
# PROBLEM 6: Create a Utils Module
# =============================================================================
"""
Create a file called 'my_utils.py' in this folder with:

1. A constant: VERSION = "1.0.0"
2. Function: slugify(text) - converts "Hello World" to "hello-world"
3. Function: truncate(text, length) - truncates text with "..."
4. Function: generate_random_string(length) - generates random alphanumeric
5. Class: Timer - context manager that measures execution time

Then import and use all of them in this file.

Example usage:
from my_utils import VERSION, slugify, truncate, generate_random_string, Timer

print(VERSION)  # 1.0.0
print(slugify("Hello World!"))  # hello-world
print(truncate("This is a long text", 10))  # This is a...

with Timer() as t:
    # do something
print(f"Took {t.elapsed} seconds")
"""

# YOUR CODE HERE:
# First, create my_utils.py, then uncomment and complete:

# from my_utils import VERSION, slugify, truncate, generate_random_string, Timer




# =============================================================================
# PROBLEM 7: Create a Package Structure
# =============================================================================
"""
Create a package called 'miniapi' with this structure:

miniapi/
├── __init__.py
├── models.py (User, Product classes)
├── validators.py (validate_email, validate_required functions)
└── responses.py (success_response, error_response functions)

__init__.py should expose:
- User, Product from models
- validate_email, validate_required from validators
- success_response, error_response from responses

Then demonstrate usage:
from miniapi import User, validate_email, success_response

Test all imports work correctly.
"""

# YOUR CODE HERE:
# First create the package, then uncomment:

# from miniapi import User, Product, validate_email, validate_required
# from miniapi import success_response, error_response




# =============================================================================
# PROBLEM 8: Working with sys Module
# =============================================================================
"""
Using the sys module:

1. Print Python version information
2. Print the module search paths
3. Create a function that accepts command line arguments:
   - If run with --help, print usage information
   - If run with --version, print "1.0.0"
   - Otherwise, print the arguments received
4. Add a custom path to sys.path
5. Get the size of an object in bytes (sys.getsizeof)

Note: You can simulate command line args by modifying sys.argv
"""

# YOUR CODE HERE:
import sys




# =============================================================================
# PROBLEM 9: HTTP Requests (if requests is installed)
# =============================================================================
"""
Using the requests library (pip install requests):

Create functions that interact with JSONPlaceholder API (https://jsonplaceholder.typicode.com):

1. get_all_users() - GET /users, return list of users
2. get_user_by_id(id) - GET /users/{id}, return user or None
3. create_user(data) - POST /users with JSON body
4. get_user_posts(user_id) - GET /users/{id}/posts
5. search_posts(query) - Search posts by title (filter locally)

Handle errors gracefully (try/except for network errors).

Note: If requests is not installed, create mock functions that return sample data.
"""

# YOUR CODE HERE:
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("requests not installed, using mock data")




# =============================================================================
# PROBLEM 10: Config Module Pattern
# =============================================================================
"""
Create a configuration system like you'd use in FastAPI/Django:

1. Create a 'config.py' module with:
   - Class Settings with class attributes for config values
   - Support for environment variables with defaults
   - Nested config for database (host, port, name)
   - Nested config for api (prefix, version, debug)

2. Create a '.env.example' file showing required variables

3. Load config in main code and demonstrate usage

Example config.py:
class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    
    class Database:
        HOST = os.getenv("DB_HOST", "localhost")
        PORT = int(os.getenv("DB_PORT", "5432"))
        ...

settings = Settings()
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS: Create a Simple CLI Tool
# =============================================================================
"""
Create a command-line tool that:

1. Uses argparse module for argument parsing
2. Commands:
   - greet <name> - prints greeting
   - calc <operation> <num1> <num2> - basic calculator
   - info - shows system information

Usage examples:
python cli.py greet John
python cli.py calc add 5 3
python cli.py info

Create this in a separate file called 'cli.py' and test it.
"""

# YOUR CODE HERE:
import argparse




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Modules & Packages Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
