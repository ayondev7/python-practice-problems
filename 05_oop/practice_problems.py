"""
Object-Oriented Programming - Practice Problems
================================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- These problems simulate real-world OOP patterns used in Django/FastAPI

Think of these as models and services you'd build in a backend application!
"""

# =============================================================================
# PROBLEM 1: Basic Class - Product
# =============================================================================
"""
Create a Product class with:

Attributes:
- name (string)
- price (float)
- quantity (int, default 0)
- category (string, default "general")

Methods:
- get_total_value() - returns price * quantity
- is_in_stock() - returns True if quantity > 0
- restock(amount) - adds to quantity
- sell(amount) - subtracts from quantity, returns False if not enough stock

Test with at least 2 products and demonstrate all methods.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: Class with Properties - User
# =============================================================================
"""
Create a User class with:

Attributes (use properties for validation):
- _username: must be 3-20 characters, alphanumeric only
- _email: must contain @ and .
- _age: must be between 13 and 120

Properties:
- username (getter only - read-only after creation)
- email (getter and setter with validation)
- age (getter and setter with validation)
- is_adult (computed property, True if age >= 18)

The constructor should validate all fields and raise ValueError if invalid.

Test with valid and invalid data.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: Inheritance - Employee System
# =============================================================================
"""
Create an employee hierarchy:

Base class Employee:
- Attributes: name, employee_id, base_salary
- Methods: 
  - get_salary() - returns base_salary
  - get_info() - returns "ID: {id}, Name: {name}"

Subclass Manager(Employee):
- Additional: department, team_size
- Override get_salary() to add 10% bonus
- Method: add_team_member() - increases team_size

Subclass Developer(Employee):
- Additional: programming_languages (list), level (junior/mid/senior)
- Override get_salary():
  - junior: base_salary
  - mid: base_salary * 1.2
  - senior: base_salary * 1.5
- Method: add_language(lang) - adds to programming_languages

Create instances and test all functionality.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 4: Dunder Methods - Vector Class
# =============================================================================
"""
Create a Vector class for 2D vectors:

Attributes: x, y

Implement these special methods:
- __init__(x, y)
- __str__ - returns "Vector(x, y)"
- __repr__ - returns "Vector(x, y)"
- __add__ - add two vectors
- __sub__ - subtract two vectors
- __mul__ - multiply by scalar (number)
- __eq__ - compare two vectors
- __abs__ - return magnitude (sqrt(x² + y²))
- __bool__ - False if both x and y are 0

Additional method:
- dot(other) - return dot product (x1*x2 + y1*y2)

Test with:
v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(v1 + v2)  # Vector(4, 6)
print(abs(v1))  # 5.0 (3-4-5 triangle)
"""

# YOUR CODE HERE:
import math




# =============================================================================
# PROBLEM 5: Bank Account System
# =============================================================================
"""
Create a banking system:

Class Account:
- Attributes: account_number, holder_name, _balance (private)
- Properties: balance (read-only)
- Methods: deposit(amount), withdraw(amount) - both return bool

Class SavingsAccount(Account):
- Additional: interest_rate
- Method: apply_interest() - adds interest to balance
- Override withdraw: cannot withdraw if balance would go below 100

Class CheckingAccount(Account):
- Additional: overdraft_limit
- Override withdraw: can go negative up to overdraft_limit

Add a Bank class:
- Maintains a list of accounts
- Methods: create_account(type, holder, initial_deposit), 
           find_account(account_number), 
           total_deposits()

Test the complete system.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 6: Shopping Cart
# =============================================================================
"""
Create an e-commerce cart system:

Class CartItem:
- Attributes: product_name, price, quantity
- Property: subtotal (price * quantity)
- Method: __str__ - returns "product_name x quantity = $subtotal"

Class ShoppingCart:
- Uses a list to store CartItems
- Methods:
  - add_item(name, price, quantity) - adds or updates existing item
  - remove_item(name) - removes item by name
  - update_quantity(name, quantity) - updates quantity
  - get_total() - sum of all subtotals
  - apply_discount(percent) - reduces total by percent
  - checkout() - returns order summary and clears cart
  - __len__ - returns number of unique items
  - __iter__ - allows iterating over items
  - __contains__ - check if product is in cart ("Laptop" in cart)

Test with multiple items and operations.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 7: API Resource Pattern (Like Django REST)
# =============================================================================
"""
Create a REST-like resource pattern:

Class APIResource (base class):
- Class attributes: resource_name, allowed_methods
- Methods (raise NotImplementedError):
  - list() - GET all
  - retrieve(id) - GET one
  - create(data) - POST
  - update(id, data) - PUT
  - delete(id) - DELETE
- Method: is_allowed(method) - checks if method is in allowed_methods

Class UserResource(APIResource):
- resource_name = "users"
- allowed_methods = ["GET", "POST", "PUT", "DELETE"]
- Internal _users dict for storage
- Implement all CRUD methods
- create() should auto-generate ID and add timestamps

Class PostResource(APIResource):
- resource_name = "posts"
- allowed_methods = ["GET", "POST"]  # No PUT/DELETE
- Implement list, retrieve, create
- update/delete should return "Method not allowed"

Test both resources with sample operations.
"""

# YOUR CODE HERE:
from datetime import datetime




# =============================================================================
# PROBLEM 8: Observer Pattern (Like Event Emitters)
# =============================================================================
"""
Implement an event system similar to Node.js EventEmitter:

Class EventEmitter:
- Methods:
  - on(event_name, callback) - register listener
  - off(event_name, callback) - remove listener
  - emit(event_name, *args, **kwargs) - call all listeners
  - once(event_name, callback) - listener that fires only once
  - listeners(event_name) - return list of listeners

Test with:
emitter = EventEmitter()
emitter.on("user_created", lambda user: print(f"Welcome, {user}!"))
emitter.on("user_created", lambda user: print(f"Sending email to {user}"))
emitter.emit("user_created", "John")
# Should print both messages
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 9: Repository Pattern
# =============================================================================
"""
Create a repository pattern (like a simple ORM):

Class BaseRepository (abstract):
- __init__(model_class) - stores the model class
- Methods (to be implemented):
  - find_all() -> list
  - find_by_id(id) -> object or None
  - find_where(**filters) -> list
  - create(data: dict) -> object
  - update(id, data: dict) -> object or None
  - delete(id) -> bool
  - count() -> int

Class InMemoryRepository(BaseRepository):
- Implements all methods using a dictionary
- Auto-generates IDs
- find_where should support multiple filters (AND logic)

Create a simple User model class and UserRepository.

Test with CRUD operations and queries like:
users = repo.find_where(role="admin", active=True)
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: Mixin Classes
# =============================================================================
"""
Create mixin classes that add functionality:

Mixin TimestampMixin:
- Adds created_at and updated_at
- Method: touch() - updates updated_at to now

Mixin SoftDeleteMixin:
- Adds is_deleted (default False) and deleted_at
- Method: soft_delete() - sets is_deleted=True and deleted_at
- Method: restore() - sets is_deleted=False and deleted_at=None

Mixin SerializerMixin:
- Method: to_dict() - converts all public attributes to dict
- Method: to_json() - returns JSON string

Class BaseModel:
- Has id attribute

Create a Post class that uses ALL mixins:
class Post(TimestampMixin, SoftDeleteMixin, SerializerMixin, BaseModel):
    def __init__(self, title, content):
        ...

Test:
post = Post("Hello", "World")
print(post.to_dict())  # Should include all fields
post.soft_delete()
print(post.to_dict())  # Should show is_deleted=True
"""

# YOUR CODE HERE:
from datetime import datetime
import json




# =============================================================================
# BONUS: Build a Mini ORM
# =============================================================================
"""
Create a simplified ORM-like system:

Class Field:
- Types: StringField, IntField, BoolField
- Each has: name, required, default
- Method: validate(value) - returns True/False

Class Model (metaclass magic optional, use simple approach):
- Subclasses define fields as class attributes
- __init__ accepts **kwargs and validates
- Methods: save(), to_dict(), validate()

Class QuerySet:
- filter(**kwargs) - returns filtered QuerySet
- first() - returns first item
- all() - returns all items
- count() - returns count

Usage:
class User(Model):
    username = StringField(required=True)
    email = StringField(required=True)
    age = IntField(default=0)
    active = BoolField(default=True)

user = User(username="john", email="john@test.com")
user.save()

users = User.objects.filter(active=True).all()
"""

# YOUR CODE HERE:




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running OOP Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
