"""
FastAPI - Practice Problems
============================

Build your FastAPI skills with these exercises.
Each problem builds on concepts from the lessons.

Note: These exercises are designed to be run with FastAPI.
To test, create a main.py with the solutions and run:
    uvicorn main:app --reload

Then test with curl, httpie, or the /docs interface.
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from enum import Enum
from pydantic import BaseModel, Field, EmailStr, validator


# =============================================================================
# SCHEMAS (Pydantic Models)
# Define these schemas for use in the exercises
# =============================================================================

class UserRole(str, Enum):
    """User role enumeration."""
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


# PROBLEM 1: Create User Schemas
# =============================================================================
class UserCreate(BaseModel):
    """
    Schema for creating a new user.
    
    Requirements:
    - email: valid email address (use EmailStr)
    - username: string, 3-20 characters, alphanumeric and underscore only
    - password: string, minimum 8 characters
    - full_name: optional string, max 100 characters
    - role: UserRole enum, default to USER
    
    Add a validator to ensure username is lowercase.
    
    Example:
        >>> user = UserCreate(
        ...     email="john@example.com",
        ...     username="John_Doe",
        ...     password="secret123"
        ... )
        >>> user.username
        'john_doe'
    """
    # Your solution here
    pass


class UserResponse(BaseModel):
    """
    Schema for user responses (excludes password).
    
    Fields:
    - id: int
    - email: str
    - username: str
    - full_name: optional str
    - role: UserRole
    - is_active: bool
    - created_at: datetime
    
    Enable ORM mode.
    """
    # Your solution here
    pass


class UserUpdate(BaseModel):
    """
    Schema for updating a user.
    
    All fields should be optional.
    
    Fields:
    - email: optional EmailStr
    - full_name: optional string
    - role: optional UserRole
    - is_active: optional bool
    """
    # Your solution here
    pass


# PROBLEM 2: Product Schemas
# =============================================================================
class ProductCreate(BaseModel):
    """
    Schema for creating a product.
    
    Fields:
    - name: string, 1-100 characters
    - description: optional string, max 1000 characters
    - price: float, must be > 0
    - quantity: int, must be >= 0
    - category: string
    - tags: optional list of strings
    
    Add custom validator to ensure price has max 2 decimal places.
    """
    # Your solution here
    pass


class ProductResponse(BaseModel):
    """Product response with computed fields."""
    # Your solution here (include id, in_stock boolean, etc.)
    pass


# PROBLEM 3: Order Schemas
# =============================================================================
class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class OrderItemCreate(BaseModel):
    """
    Order item schema.
    
    Fields:
    - product_id: int
    - quantity: int, must be > 0
    """
    # Your solution here
    pass


class OrderCreate(BaseModel):
    """
    Order creation schema.
    
    Fields:
    - customer_email: EmailStr
    - items: list of OrderItemCreate, at least 1 item
    - shipping_address: string, min 10 characters
    - notes: optional string
    
    Add validator to ensure no duplicate product_ids in items.
    """
    # Your solution here
    pass


# =============================================================================
# SIMULATED DATABASE
# Use this for exercises (in real app, use SQLAlchemy)
# =============================================================================

class FakeDB:
    """Simulated database for exercises."""
    
    def __init__(self):
        self.users: Dict[int, dict] = {}
        self.products: Dict[int, dict] = {}
        self.orders: Dict[int, dict] = {}
        self._user_id = 1
        self._product_id = 1
        self._order_id = 1
    
    def add_user(self, user_data: dict) -> dict:
        user = {"id": self._user_id, **user_data, "created_at": datetime.utcnow()}
        self.users[self._user_id] = user
        self._user_id += 1
        return user
    
    def get_user(self, user_id: int) -> Optional[dict]:
        return self.users.get(user_id)
    
    def get_user_by_email(self, email: str) -> Optional[dict]:
        for user in self.users.values():
            if user["email"] == email:
                return user
        return None


# Global instance
db = FakeDB()


# =============================================================================
# PROBLEM 4: Basic CRUD Endpoints
# =============================================================================
"""
Implement these endpoints for a FastAPI app:

1. GET /users - List all users
   - Query params: skip (default 0), limit (default 10), role (optional filter)
   - Return: List[UserResponse]

2. GET /users/{user_id} - Get single user
   - Path param: user_id (int)
   - Return: UserResponse
   - Raise 404 if not found

3. POST /users - Create user
   - Body: UserCreate
   - Return: UserResponse with status 201
   - Raise 400 if email already exists

4. PUT /users/{user_id} - Update user
   - Path param: user_id (int)
   - Body: UserUpdate
   - Return: UserResponse
   - Raise 404 if not found

5. DELETE /users/{user_id} - Delete user
   - Path param: user_id (int)
   - Return: {"message": "User deleted"}
   - Raise 404 if not found
"""

# Write your endpoint implementations here:
# (These would go in main.py with FastAPI)

def create_user_endpoint_example():
    """
    Example structure for POST /users endpoint.
    
    from fastapi import FastAPI, HTTPException
    
    app = FastAPI()
    
    @app.post("/users", response_model=UserResponse, status_code=201)
    def create_user(user: UserCreate):
        # Check if email exists
        if db.get_user_by_email(user.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        
        # Create user
        user_data = user.dict()
        user_data["hashed_password"] = hash_password(user_data.pop("password"))
        user_data["is_active"] = True
        
        new_user = db.add_user(user_data)
        return new_user
    """
    pass


# =============================================================================
# PROBLEM 5: Search and Filter Endpoint
# =============================================================================
"""
Implement a search endpoint:

GET /users/search
    Query params:
    - q: search term (searches username and full_name)
    - role: filter by role
    - is_active: filter by active status
    - created_after: filter by created_at > date
    - created_before: filter by created_at < date
    - sort_by: field to sort by (default: created_at)
    - sort_order: "asc" or "desc" (default: desc)
    - page: page number (default: 1)
    - page_size: items per page (default: 10)
    
    Return: {
        "items": List[UserResponse],
        "total": int,
        "page": int,
        "page_size": int,
        "pages": int
    }
"""


# =============================================================================
# PROBLEM 6: Dependency Injection
# =============================================================================
"""
Create these dependencies:

1. get_db() - Database session dependency
   Yields a database session and closes it after request

2. get_current_user() - Authentication dependency
   Reads Bearer token from Authorization header
   Returns user or raises 401

3. require_role(roles: List[UserRole]) - Role-based access
   Returns a dependency that checks if current user has required role
   Raises 403 if not authorized

Example usage:
    @app.get("/admin")
    def admin_only(user: User = Depends(require_role([UserRole.ADMIN]))):
        return {"message": "Welcome admin"}
"""

# Write your dependencies here:

def get_db():
    """
    Database dependency.
    
    In real app:
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()
    """
    # Your solution here
    pass


def get_current_user():
    """
    Authentication dependency.
    
    Should:
    1. Get Authorization header
    2. Extract Bearer token
    3. Validate token
    4. Return user from database
    """
    # Your solution here
    pass


def require_role(allowed_roles: List[UserRole]):
    """
    Role authorization dependency factory.
    
    Returns a dependency that checks user role.
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 7: Error Handling
# =============================================================================
"""
Create custom exceptions and handlers:

1. UserNotFoundError - for user not found
2. DuplicateEmailError - for duplicate email
3. InsufficientStockError - for order with not enough product stock
4. InvalidOrderError - for invalid order data

Each exception should have appropriate:
- Status code
- Error message
- Additional details

Create exception handlers that return consistent error responses:
{
    "error": {
        "code": "ERROR_CODE",
        "message": "Human readable message",
        "details": {}  # Optional additional info
    }
}
"""


class AppException(Exception):
    """Base exception for application."""
    status_code: int = 500
    error_code: str = "INTERNAL_ERROR"
    message: str = "An error occurred"
    
    def __init__(self, message: str = None, details: dict = None):
        self.message = message or self.message
        self.details = details or {}


class UserNotFoundError(AppException):
    """User not found exception."""
    # Your solution here
    pass


class DuplicateEmailError(AppException):
    """Duplicate email exception."""
    # Your solution here
    pass


# =============================================================================
# PROBLEM 8: Pagination Helper
# =============================================================================

class PaginatedResponse(BaseModel):
    """Generic paginated response."""
    items: List[Any]
    total: int
    page: int
    page_size: int
    pages: int
    has_next: bool
    has_prev: bool


def paginate(
    items: List[Any],
    page: int = 1,
    page_size: int = 10
) -> PaginatedResponse:
    """
    Paginate a list of items.
    
    Args:
        items: Full list of items
        page: Page number (1-indexed)
        page_size: Items per page
        
    Returns:
        PaginatedResponse with paginated items and metadata
        
    Example:
        >>> items = list(range(100))
        >>> result = paginate(items, page=2, page_size=10)
        >>> result.items
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
        >>> result.has_next
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 9: Request Validation
# =============================================================================
"""
Create schemas with complex validation:

1. PasswordChangeRequest
   - current_password: str
   - new_password: str (min 8 chars, must have uppercase, lowercase, digit)
   - confirm_password: str
   
   Validator: new_password and confirm_password must match
   Validator: new_password must not equal current_password

2. DateRangeQuery
   - start_date: date
   - end_date: date
   
   Validator: end_date must be >= start_date
   Validator: range cannot exceed 365 days

3. BulkUserCreate
   - users: List[UserCreate] (1-100 items)
   
   Validator: all emails must be unique within the list
"""

class PasswordChangeRequest(BaseModel):
    """Password change request with validation."""
    # Your solution here
    pass


class DateRangeQuery(BaseModel):
    """Date range query with validation."""
    # Your solution here
    pass


class BulkUserCreate(BaseModel):
    """Bulk user creation with validation."""
    # Your solution here
    pass


# =============================================================================
# PROBLEM 10: Complete API Router
# =============================================================================
"""
Create a complete products router with:

Endpoints:
- GET /products - List products with pagination and filters
- GET /products/{product_id} - Get single product
- POST /products - Create product (admin only)
- PUT /products/{product_id} - Update product (admin only)
- DELETE /products/{product_id} - Delete product (admin only)
- POST /products/{product_id}/reviews - Add review
- GET /products/{product_id}/reviews - Get product reviews

Include:
- Proper response models
- Error handling
- Authentication/authorization where needed
- Input validation
- Pagination for list endpoints
"""

# Write your router implementation here:
# (This would typically be in routers/products.py)

"""
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List

router = APIRouter(
    prefix="/products",
    tags=["products"]
)

@router.get("/", response_model=PaginatedResponse)
def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    in_stock: Optional[bool] = None
):
    # Your implementation
    pass
"""


# =============================================================================
# PROBLEM 11: Background Tasks
# =============================================================================
"""
Implement these background task scenarios:

1. send_welcome_email(email: str, username: str)
   Called after user registration

2. update_product_stats(product_id: int)
   Called after order is placed

3. send_order_notification(order_id: int, customer_email: str)
   Called after order status changes

4. cleanup_expired_sessions()
   Scheduled task to remove expired sessions

Write the task functions and show how they'd be used in endpoints.
"""

def send_welcome_email(email: str, username: str):
    """
    Send welcome email to new user.
    
    In real app, would use email service.
    """
    # Your solution here
    pass


def update_product_stats(product_id: int):
    """
    Update product statistics after purchase.
    """
    # Your solution here
    pass


# Example endpoint using background tasks:
"""
from fastapi import BackgroundTasks

@app.post("/users", response_model=UserResponse)
def create_user(
    user: UserCreate,
    background_tasks: BackgroundTasks
):
    new_user = db.add_user(user.dict())
    
    # Send welcome email in background
    background_tasks.add_task(
        send_welcome_email,
        email=new_user["email"],
        username=new_user["username"]
    )
    
    return new_user
"""


# =============================================================================
# PROBLEM 12: Middleware Implementation
# =============================================================================
"""
Create these middleware:

1. RequestLoggingMiddleware
   - Log method, path, status code, duration
   - Include request ID in logs and response headers

2. RateLimitMiddleware
   - Limit requests per IP
   - Return 429 when limit exceeded
   - Include rate limit headers (X-RateLimit-Limit, X-RateLimit-Remaining)

3. ErrorHandlingMiddleware
   - Catch all exceptions
   - Return consistent error format
   - Log errors for monitoring
"""

# Example middleware structure:
"""
from fastapi import Request
import time
import uuid

@app.middleware("http")
async def request_logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()
    
    # Add request ID to request state
    request.state.request_id = request_id
    
    response = await call_next(request)
    
    # Calculate duration
    duration = time.time() - start_time
    
    # Log request
    print(f"{request_id} | {request.method} {request.url.path} | {response.status_code} | {duration:.3f}s")
    
    # Add request ID to response headers
    response.headers["X-Request-ID"] = request_id
    
    return response
"""


# =============================================================================
# PROBLEM 13: Testing Endpoints
# =============================================================================
"""
Write pytest tests for your API:

1. test_create_user_success
2. test_create_user_duplicate_email
3. test_get_user_not_found
4. test_update_user
5. test_delete_user
6. test_list_users_pagination
7. test_search_users
8. test_authentication_required
9. test_admin_only_endpoint
10. test_validation_error

Use TestClient from fastapi.testclient
"""

# Example test structure:
"""
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def test_user():
    return {
        "email": "test@example.com",
        "username": "testuser",
        "password": "Password123"
    }

def test_create_user_success(client, test_user):
    response = client.post("/users", json=test_user)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == test_user["email"]
    assert "id" in data
    assert "password" not in data

def test_create_user_duplicate_email(client, test_user):
    # Create first user
    client.post("/users", json=test_user)
    
    # Try to create duplicate
    response = client.post("/users", json=test_user)
    assert response.status_code == 400
    assert "already" in response.json()["detail"].lower()
"""


# =============================================================================
# PROBLEM 14: API Documentation
# =============================================================================
"""
Enhance your API documentation:

1. Add descriptions to all endpoints
2. Add example requests/responses
3. Add tags for grouping
4. Add security schemes
5. Customize OpenAPI schema

Example:
    @app.post(
        "/users",
        response_model=UserResponse,
        status_code=201,
        summary="Create a new user",
        description="Create a new user account. Email must be unique.",
        response_description="The created user",
        tags=["users"],
        responses={
            201: {"description": "User created successfully"},
            400: {"description": "Email already exists"},
            422: {"description": "Validation error"}
        }
    )
"""


# =============================================================================
# PROBLEM 15: Complete Mini-Project
# =============================================================================
"""
Build a complete Task Management API:

Models:
- User (id, email, username, password, role)
- Task (id, title, description, status, priority, due_date, assignee_id, creator_id)
- Comment (id, task_id, user_id, content, created_at)

Endpoints:
- Auth: POST /auth/register, POST /auth/login, GET /auth/me
- Users: CRUD operations (admin only for some)
- Tasks: CRUD with filters, assignment, status changes
- Comments: Create, list by task

Features:
- JWT authentication
- Role-based access control
- Input validation
- Pagination
- Search and filters
- Background tasks (email notifications)
- Error handling
- Tests

This combines everything you've learned!
"""


# =============================================================================
# SOLUTIONS TEMPLATE
# =============================================================================

def run_tests():
    """Run basic validation tests."""
    print("Running FastAPI practice tests...\n")
    
    # Test 1: UserCreate schema
    print("Test 1: UserCreate schema")
    try:
        # This would test your UserCreate implementation
        print("  ⏳ Implement UserCreate schema to test")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 2: ProductCreate schema
    print("Test 2: ProductCreate schema")
    try:
        # This would test your ProductCreate implementation
        print("  ⏳ Implement ProductCreate schema to test")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 3: Pagination helper
    print("Test 3: Pagination helper")
    try:
        items = list(range(100))
        result = paginate(items, page=2, page_size=10)
        if result:
            assert result.items == list(range(10, 20)), "Wrong items"
            assert result.has_next == True, "Should have next page"
            assert result.has_prev == True, "Should have prev page"
            print("  ✓ Passed")
        else:
            print("  ⏳ Implement paginate function to test")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    print("\n" + "=" * 50)
    print("Create a FastAPI app with your solutions and test with:")
    print("  uvicorn main:app --reload")
    print("  Visit http://localhost:8000/docs for Swagger UI")


if __name__ == "__main__":
    run_tests()
