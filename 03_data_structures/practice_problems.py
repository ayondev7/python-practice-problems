"""
Data Structures - Practice Problems
====================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- These problems mirror real-world backend data manipulation scenarios

Think of these as data transformations you'd do in Express controllers!
"""

# =============================================================================
# PROBLEM 1: List Manipulation
# =============================================================================
"""
You have a list of temperatures in Fahrenheit:
temps_f = [32, 68, 95, 14, 104, 77, 50]

1. Convert all temperatures to Celsius: (F - 32) * 5/9
2. Round each to 1 decimal place
3. Find the average temperature in Celsius
4. Find the hottest and coldest day (in Celsius)
5. Sort the Celsius temps in descending order (hottest first)

Print all results with labels.
"""

# YOUR CODE HERE:
temps_f = [32, 68, 95, 14, 104, 77, 50]




# =============================================================================
# PROBLEM 2: Dictionary Operations
# =============================================================================
"""
You're building a user profile system.

Start with this user:
user = {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
}

1. Add a "created_at" field with value "2024-01-15"
2. Add a nested "profile" dictionary with "firstName", "lastName", "bio"
3. Add a "settings" dictionary with "theme" = "dark" and "notifications" = True
4. Update the email to "john.doe@newdomain.com"
5. Print the complete user object in a nice format
6. Create a function get_full_name(user) that returns "firstName lastName"
"""

# YOUR CODE HERE:
user = {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
}




# =============================================================================
# PROBLEM 3: Remove Duplicates and Count
# =============================================================================
"""
Given a list of website visits (like analytics data):
visits = ["home", "about", "home", "products", "home", "contact", 
          "products", "about", "home", "products", "checkout", "home"]

1. Get a list of unique pages visited (use a set)
2. Count how many times each page was visited (create a dictionary)
3. Find the most visited page
4. Find pages visited only once
5. Sort pages by visit count (most to least)
"""

# YOUR CODE HERE:
visits = ["home", "about", "home", "products", "home", "contact", 
          "products", "about", "home", "products", "checkout", "home"]




# =============================================================================
# PROBLEM 4: Tuple Unpacking and Operations
# =============================================================================
"""
You have coordinates representing a delivery route:
route = [(0, 0), (3, 4), (6, 8), (9, 12), (12, 16)]

Each tuple is (x, y) coordinates.

1. Calculate the distance between each consecutive point
   Distance formula: sqrt((x2-x1)² + (y2-y1)²)
2. Calculate the total route distance
3. Find the midpoint of the entire route (average of all x and all y)
4. Unpack the first and last points into separate variables

Hint: import math and use math.sqrt()
"""

# YOUR CODE HERE:
import math
route = [(0, 0), (3, 4), (6, 8), (9, 12), (12, 16)]




# =============================================================================
# PROBLEM 5: Nested Data Structure Manipulation
# =============================================================================
"""
You have an e-commerce order system:
orders = [
    {
        "order_id": "ORD001",
        "customer": "Alice",
        "items": [
            {"name": "Laptop", "price": 999.99, "qty": 1},
            {"name": "Mouse", "price": 29.99, "qty": 2}
        ],
        "status": "delivered"
    },
    {
        "order_id": "ORD002",
        "customer": "Bob",
        "items": [
            {"name": "Keyboard", "price": 79.99, "qty": 1},
            {"name": "Monitor", "price": 299.99, "qty": 2}
        ],
        "status": "pending"
    },
    {
        "order_id": "ORD003",
        "customer": "Alice",
        "items": [
            {"name": "Headphones", "price": 149.99, "qty": 1}
        ],
        "status": "delivered"
    }
]

Calculate:
1. Total revenue from all orders (sum of price * qty for all items)
2. Order totals for each order (add "total" field to each order)
3. Total spent by each customer
4. List of all unique products sold
5. Orders by status (group into a dictionary)
"""

# YOUR CODE HERE:
orders = [
    {
        "order_id": "ORD001",
        "customer": "Alice",
        "items": [
            {"name": "Laptop", "price": 999.99, "qty": 1},
            {"name": "Mouse", "price": 29.99, "qty": 2}
        ],
        "status": "delivered"
    },
    {
        "order_id": "ORD002",
        "customer": "Bob",
        "items": [
            {"name": "Keyboard", "price": 79.99, "qty": 1},
            {"name": "Monitor", "price": 299.99, "qty": 2}
        ],
        "status": "pending"
    },
    {
        "order_id": "ORD003",
        "customer": "Alice",
        "items": [
            {"name": "Headphones", "price": 149.99, "qty": 1}
        ],
        "status": "delivered"
    }
]




# =============================================================================
# PROBLEM 6: Set Operations for Permissions
# =============================================================================
"""
You're building a role-based access control system (like in Express middleware).

admin_permissions = {"read", "write", "delete", "manage_users", "view_analytics"}
moderator_permissions = {"read", "write", "delete", "ban_users"}
user_permissions = {"read", "write"}
guest_permissions = {"read"}

1. What permissions do admins have that moderators don't?
2. What permissions are common to both admin and moderator?
3. What permissions does a user have that a guest doesn't?
4. Combine all unique permissions across all roles
5. Check if moderator permissions are a subset of admin permissions
6. A new user has: {"read", "write", "hack_system"} - find invalid permissions
"""

# YOUR CODE HERE:
admin_permissions = {"read", "write", "delete", "manage_users", "view_analytics"}
moderator_permissions = {"read", "write", "delete", "ban_users"}
user_permissions = {"read", "write"}
guest_permissions = {"read"}




# =============================================================================
# PROBLEM 7: String Processing Pipeline
# =============================================================================
"""
You're processing log data (like parsing server logs):
log_entries = '''
2024-01-15 10:30:22 INFO User login: john_doe
2024-01-15 10:31:45 ERROR Database connection failed
2024-01-15 10:32:00 INFO User login: jane_smith
2024-01-15 10:33:15 WARN High memory usage detected
2024-01-15 10:34:00 ERROR Authentication failed: invalid_user
2024-01-15 10:35:30 INFO User logout: john_doe
'''

Parse and process:
1. Split into individual log entries
2. Extract all ERROR entries
3. Extract all usernames mentioned (after "User login:" or "User logout:")
4. Count entries by log level (INFO, ERROR, WARN)
5. Get the timestamp of the first error
"""

# YOUR CODE HERE:
log_entries = '''
2024-01-15 10:30:22 INFO User login: john_doe
2024-01-15 10:31:45 ERROR Database connection failed
2024-01-15 10:32:00 INFO User login: jane_smith
2024-01-15 10:33:15 WARN High memory usage detected
2024-01-15 10:34:00 ERROR Authentication failed: invalid_user
2024-01-15 10:35:30 INFO User logout: john_doe
'''




# =============================================================================
# PROBLEM 8: Data Transformation (API Response Formatting)
# =============================================================================
"""
Raw database response (like from Prisma/Mongoose):
raw_users = [
    {"_id": "abc123", "first_name": "John", "last_name": "Doe", "email_address": "john@test.com", "is_active": 1},
    {"_id": "def456", "first_name": "Jane", "last_name": "Smith", "email_address": "jane@test.com", "is_active": 0},
    {"_id": "ghi789", "first_name": "Bob", "last_name": "Wilson", "email_address": "bob@test.com", "is_active": 1},
]

Transform to API response format:
1. Rename "_id" to "id"
2. Combine "first_name" and "last_name" into "fullName"
3. Rename "email_address" to "email"
4. Convert "is_active" from 1/0 to True/False boolean
5. Add a "displayName" field: "FirstName L." (e.g., "John D.")
6. Filter out inactive users for the final response
"""

# YOUR CODE HERE:
raw_users = [
    {"_id": "abc123", "first_name": "John", "last_name": "Doe", "email_address": "john@test.com", "is_active": 1},
    {"_id": "def456", "first_name": "Jane", "last_name": "Smith", "email_address": "jane@test.com", "is_active": 0},
    {"_id": "ghi789", "first_name": "Bob", "last_name": "Wilson", "email_address": "bob@test.com", "is_active": 1},
]




# =============================================================================
# PROBLEM 9: Inventory Management System
# =============================================================================
"""
Build a simple inventory tracker:

inventory = {
    "SKU001": {"name": "Widget A", "quantity": 100, "price": 9.99, "reorder_level": 20},
    "SKU002": {"name": "Widget B", "quantity": 15, "price": 19.99, "reorder_level": 25},
    "SKU003": {"name": "Gadget X", "quantity": 50, "price": 49.99, "reorder_level": 10},
    "SKU004": {"name": "Gadget Y", "quantity": 5, "price": 99.99, "reorder_level": 15},
}

Create functions:
1. get_low_stock_items() - items where quantity <= reorder_level
2. calculate_inventory_value() - total value of all items (qty * price)
3. update_quantity(sku, change) - add/subtract quantity, return new quantity
4. get_items_by_price_range(min_price, max_price) - filter by price
5. generate_reorder_report() - list items to reorder with suggested order quantity (reorder_level * 2 - current quantity)
"""

# YOUR CODE HERE:
inventory = {
    "SKU001": {"name": "Widget A", "quantity": 100, "price": 9.99, "reorder_level": 20},
    "SKU002": {"name": "Widget B", "quantity": 15, "price": 19.99, "reorder_level": 25},
    "SKU003": {"name": "Gadget X", "quantity": 50, "price": 49.99, "reorder_level": 10},
    "SKU004": {"name": "Gadget Y", "quantity": 5, "price": 99.99, "reorder_level": 15},
}




# =============================================================================
# PROBLEM 10: Query Builder (Like Prisma/Mongoose)
# =============================================================================
"""
Create a simple in-memory "query builder" for this dataset:

data = [
    {"id": 1, "name": "Alice", "department": "Engineering", "salary": 75000, "years": 3},
    {"id": 2, "name": "Bob", "department": "Marketing", "salary": 60000, "years": 5},
    {"id": 3, "name": "Charlie", "department": "Engineering", "salary": 85000, "years": 7},
    {"id": 4, "name": "Diana", "department": "HR", "salary": 55000, "years": 2},
    {"id": 5, "name": "Eve", "department": "Engineering", "salary": 90000, "years": 8},
    {"id": 6, "name": "Frank", "department": "Marketing", "salary": 65000, "years": 4},
]

Implement these "query" functions:
1. find_by_id(id) - return single record or None
2. find_where(field, value) - return all matching records
3. find_where_gt(field, value) - greater than
4. find_where_lt(field, value) - less than
5. select_fields(records, fields) - return only specified fields
6. order_by(records, field, desc=False) - sort records
7. Bonus: Chain them! get Engineering dept, salary > 80000, sorted by years desc

Example usage:
engineers = find_where("department", "Engineering")
high_paid = find_where_gt("salary", 80000)
result = select_fields(engineers, ["name", "salary"])
"""

# YOUR CODE HERE:
data = [
    {"id": 1, "name": "Alice", "department": "Engineering", "salary": 75000, "years": 3},
    {"id": 2, "name": "Bob", "department": "Marketing", "salary": 60000, "years": 5},
    {"id": 3, "name": "Charlie", "department": "Engineering", "salary": 85000, "years": 7},
    {"id": 4, "name": "Diana", "department": "HR", "salary": 55000, "years": 2},
    {"id": 5, "name": "Eve", "department": "Engineering", "salary": 90000, "years": 8},
    {"id": 6, "name": "Frank", "department": "Marketing", "salary": 65000, "years": 4},
]




# =============================================================================
# BONUS: Build a Simple JSON-like Data Store
# =============================================================================
"""
Create a class-free "data store" using dictionaries:

Operations needed:
- create(collection, item) - add item with auto-generated ID
- read(collection, id) - get item by ID
- update(collection, id, updates) - partial update
- delete(collection, id) - remove item
- list_all(collection) - get all items

Store structure:
store = {
    "users": {},
    "posts": {}
}

Example usage:
create("users", {"name": "John", "email": "john@test.com"})
# Returns: {"id": 1, "name": "John", "email": "john@test.com"}

update("users", 1, {"email": "new@email.com"})
# Returns updated user
"""

# YOUR CODE HERE:
store = {
    "users": {},
    "posts": {}
}
next_id = {"users": 1, "posts": 1}




# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running Data Structures Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
