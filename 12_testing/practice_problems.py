"""
Testing in Python - Practice Problems
======================================

Practice writing tests with pytest. These problems simulate real-world
testing scenarios you'll encounter when building APIs.

To run tests: pytest practice_problems.py -v
"""

import pytest
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
from dataclasses import dataclass
from unittest.mock import Mock, patch, AsyncMock


# =============================================================================
# CODE TO TEST (Don't modify this section)
# =============================================================================

class ValidationError(Exception):
    """Custom validation error."""
    pass


class NotFoundError(Exception):
    """Resource not found error."""
    pass


def validate_email(email: str) -> bool:
    """Validate email format."""
    if not email or not isinstance(email, str):
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    local, domain = parts
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    return True


def validate_password(password: str) -> Dict[str, Any]:
    """
    Validate password strength.
    Returns dict with is_valid and errors list.
    """
    errors = []
    
    if len(password) < 8:
        errors.append("Password must be at least 8 characters")
    if not any(c.isupper() for c in password):
        errors.append("Password must contain uppercase letter")
    if not any(c.islower() for c in password):
        errors.append("Password must contain lowercase letter")
    if not any(c.isdigit() for c in password):
        errors.append("Password must contain a digit")
    
    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }


class Calculator:
    """Simple calculator with history."""
    
    def __init__(self):
        self.history: List[str] = []
    
    def add(self, a: float, b: float) -> float:
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a: float, b: float) -> float:
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a: float, b: float) -> float:
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def clear_history(self):
        self.history = []


@dataclass
class User:
    id: int
    name: str
    email: str
    is_active: bool = True
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()


class UserRepository:
    """In-memory user repository."""
    
    def __init__(self):
        self._users: Dict[int, User] = {}
        self._next_id = 1
    
    def create(self, name: str, email: str) -> User:
        if not validate_email(email):
            raise ValidationError("Invalid email format")
        
        # Check for duplicate email
        for user in self._users.values():
            if user.email == email:
                raise ValidationError("Email already exists")
        
        user = User(id=self._next_id, name=name, email=email)
        self._users[self._next_id] = user
        self._next_id += 1
        return user
    
    def get(self, user_id: int) -> User:
        if user_id not in self._users:
            raise NotFoundError(f"User {user_id} not found")
        return self._users[user_id]
    
    def get_all(self) -> List[User]:
        return list(self._users.values())
    
    def update(self, user_id: int, **kwargs) -> User:
        user = self.get(user_id)
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        return user
    
    def delete(self, user_id: int) -> None:
        if user_id not in self._users:
            raise NotFoundError(f"User {user_id} not found")
        del self._users[user_id]
    
    def find_by_email(self, email: str) -> Optional[User]:
        for user in self._users.values():
            if user.email == email:
                return user
        return None


class ExternalAPIClient:
    """Simulates external API client (for mocking practice)."""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
    
    def get_user_data(self, user_id: int) -> Dict:
        """This would normally make HTTP request."""
        raise NotImplementedError("Use mock in tests")
    
    async def async_get_user_data(self, user_id: int) -> Dict:
        """Async version."""
        raise NotImplementedError("Use mock in tests")


class UserService:
    """Service that uses repository and external API."""
    
    def __init__(self, repository: UserRepository, api_client: ExternalAPIClient):
        self.repository = repository
        self.api_client = api_client
    
    def create_user_with_profile(self, name: str, email: str) -> Dict:
        """Create user and fetch additional profile data from external API."""
        user = self.repository.create(name, email)
        
        try:
            profile_data = self.api_client.get_user_data(user.id)
        except Exception:
            profile_data = {}
        
        return {
            "user": user,
            "profile": profile_data
        }
    
    def get_enriched_user(self, user_id: int) -> Dict:
        """Get user with additional data from external API."""
        user = self.repository.get(user_id)
        external_data = self.api_client.get_user_data(user_id)
        
        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "external_data": external_data
        }


# =============================================================================
# PROBLEM 1: Basic Test Writing
# Write tests for the validate_email function
# =============================================================================

# TODO: Write at least 5 tests for validate_email
# Test valid emails, invalid emails, edge cases

def test_validate_email_valid():
    """Test that valid emails return True."""
    # Your test here
    pass


def test_validate_email_invalid_no_at():
    """Test that email without @ returns False."""
    # Your test here
    pass


# Add more tests...


# =============================================================================
# PROBLEM 2: Testing with Assertions
# Write comprehensive tests for validate_password
# =============================================================================

# TODO: Write tests that check both is_valid and error messages

def test_password_valid():
    """Test that strong password passes validation."""
    # Your test here
    pass


def test_password_too_short():
    """Test that short password fails with correct error."""
    # Your test here
    pass


# Add more tests...


# =============================================================================
# PROBLEM 3: Parametrized Tests
# Convert repetitive tests to parametrized tests
# =============================================================================

# TODO: Use @pytest.mark.parametrize for email validation
# Test at least 10 different email cases in one test function

@pytest.mark.parametrize("email,expected", [
    # Add your test cases here
    # ("user@example.com", True),
    # ("invalid", False),
])
def test_email_validation_parametrized(email, expected):
    """Test multiple email validation cases."""
    pass  # Your assertion here


# =============================================================================
# PROBLEM 4: Testing Classes with Fixtures
# Write tests for Calculator class using fixtures
# =============================================================================

@pytest.fixture
def calculator():
    """Provide a fresh Calculator instance for each test."""
    # Your fixture here
    pass


def test_calculator_add(calculator):
    """Test addition."""
    # Your test here
    pass


def test_calculator_divide_by_zero(calculator):
    """Test that division by zero raises ValueError."""
    # Your test here
    pass


def test_calculator_history(calculator):
    """Test that operations are recorded in history."""
    # Your test here
    pass


# =============================================================================
# PROBLEM 5: Testing Repository Pattern
# Write tests for UserRepository
# =============================================================================

@pytest.fixture
def user_repo():
    """Provide a fresh UserRepository."""
    # Your fixture here
    pass


def test_repo_create_user(user_repo):
    """Test creating a user."""
    # Your test here
    pass


def test_repo_create_duplicate_email(user_repo):
    """Test that duplicate email raises ValidationError."""
    # Your test here
    pass


def test_repo_get_nonexistent(user_repo):
    """Test that getting nonexistent user raises NotFoundError."""
    # Your test here
    pass


def test_repo_update_user(user_repo):
    """Test updating a user."""
    # Your test here
    pass


def test_repo_delete_user(user_repo):
    """Test deleting a user."""
    # Your test here
    pass


# =============================================================================
# PROBLEM 6: Mocking External Dependencies
# Write tests for UserService that mock the API client
# =============================================================================

@pytest.fixture
def mock_api_client():
    """Provide a mocked ExternalAPIClient."""
    # Your fixture here - create a Mock
    pass


@pytest.fixture
def user_service(user_repo, mock_api_client):
    """Provide UserService with mocked dependencies."""
    # Your fixture here
    pass


def test_service_create_user_with_profile(user_service, mock_api_client):
    """Test creating user fetches profile from external API."""
    # Configure mock_api_client.get_user_data to return test data
    # Call user_service.create_user_with_profile
    # Assert the result and that mock was called
    pass


def test_service_create_user_api_failure(user_service, mock_api_client):
    """Test that user is created even if external API fails."""
    # Configure mock to raise exception
    # Verify user is still created
    pass


def test_service_get_enriched_user(user_service, user_repo, mock_api_client):
    """Test getting user with external data."""
    # Setup: create user in repo
    # Configure mock
    # Call get_enriched_user
    # Assert result
    pass


# =============================================================================
# PROBLEM 7: Testing with patch
# Use patch decorator to mock imports
# =============================================================================

# Assume there's a function that uses datetime.now()
def get_user_age_in_days(user: User) -> int:
    """Calculate how many days since user was created."""
    now = datetime.now()
    delta = now - user.created_at
    return delta.days


def test_user_age_in_days():
    """Test age calculation by mocking datetime."""
    # Use @patch or with patch() to mock datetime.now()
    # Create user with known created_at
    # Assert correct age is returned
    pass


# =============================================================================
# PROBLEM 8: Testing Exceptions with Context
# Test exception details
# =============================================================================

def test_validation_error_message():
    """Test that ValidationError has correct message."""
    # Create scenario that raises ValidationError
    # Use pytest.raises with match parameter or exc_info
    # Verify exception message
    pass


def test_not_found_error_contains_id():
    """Test that NotFoundError message contains the ID."""
    # Test that error message includes the user_id
    pass


# =============================================================================
# PROBLEM 9: Async Testing
# Write async tests
# =============================================================================

# Async function to test
async def async_fetch_users(user_ids: List[int], client: ExternalAPIClient) -> List[Dict]:
    """Fetch multiple users concurrently."""
    import asyncio
    tasks = [client.async_get_user_data(uid) for uid in user_ids]
    return await asyncio.gather(*tasks)


@pytest.mark.asyncio
async def test_async_fetch_users():
    """Test async user fetching with mocked client."""
    # Create AsyncMock for client
    # Configure mock to return test data
    # Call async_fetch_users
    # Assert results
    pass


# =============================================================================
# PROBLEM 10: Testing Edge Cases
# Write tests for boundary conditions
# =============================================================================

def test_empty_repository():
    """Test operations on empty repository."""
    # Test get_all returns empty list
    # Test find_by_email returns None
    pass


def test_user_with_special_characters():
    """Test user creation with special characters in name."""
    # Test names with unicode, spaces, special chars
    pass


def test_email_case_sensitivity():
    """Test email handling with different cases."""
    # Test if Test@Example.com and test@example.com are treated same/different
    pass


# =============================================================================
# PROBLEM 11: Test Organization with Classes
# Organize related tests in a class
# =============================================================================

class TestUserRepository:
    """Group all UserRepository tests."""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for all tests in this class."""
        self.repo = UserRepository()
    
    def test_create(self):
        """Test user creation."""
        # Your test here
        pass
    
    def test_read(self):
        """Test user retrieval."""
        # Your test here
        pass
    
    def test_update(self):
        """Test user update."""
        # Your test here
        pass
    
    def test_delete(self):
        """Test user deletion."""
        # Your test here
        pass


# =============================================================================
# PROBLEM 12: Testing with Markers
# Use custom markers to categorize tests
# =============================================================================

@pytest.mark.slow
def test_slow_operation():
    """Simulate a slow test."""
    import time
    time.sleep(0.1)
    assert True


@pytest.mark.integration
def test_integration_scenario():
    """Test that would require external services."""
    # Mark as integration test
    # In real scenario, this would connect to real database
    pass


# =============================================================================
# PROBLEM 13: Fixture Scope Testing
# Understand fixture scopes
# =============================================================================

@pytest.fixture(scope="module")
def expensive_resource():
    """Resource created once per module."""
    print("\nCreating expensive resource")
    resource = {"id": 1, "data": "expensive"}
    yield resource
    print("\nCleaning up expensive resource")


def test_uses_expensive_resource_1(expensive_resource):
    """First test using expensive resource."""
    assert expensive_resource["id"] == 1


def test_uses_expensive_resource_2(expensive_resource):
    """Second test using same resource instance."""
    assert expensive_resource["data"] == "expensive"


# =============================================================================
# PROBLEM 14: Testing Side Effects
# Test that functions have expected side effects
# =============================================================================

def test_calculator_modifies_history():
    """Test that operations modify history list."""
    calc = Calculator()
    
    # Verify history is empty initially
    # Perform operations
    # Verify history contains expected entries
    pass


def test_repository_state_after_operations():
    """Test repository state after multiple operations."""
    repo = UserRepository()
    
    # Create multiple users
    # Delete one
    # Verify correct final state
    pass


# =============================================================================
# PROBLEM 15: Writing a Test Suite
# Create a comprehensive test suite for a complete feature
# =============================================================================

class TestUserWorkflow:
    """
    End-to-end test suite for user management workflow.
    
    Test the complete lifecycle:
    1. Create user
    2. Read user
    3. Update user
    4. Search user
    5. Delete user
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for workflow tests."""
        self.repo = UserRepository()
        self.test_email = "workflow@test.com"
        self.test_name = "Workflow User"
    
    def test_01_create_user(self):
        """Step 1: Create a new user."""
        # Create user and store for later tests
        pass
    
    def test_02_read_user(self):
        """Step 2: Read the created user."""
        pass
    
    def test_03_update_user(self):
        """Step 3: Update user details."""
        pass
    
    def test_04_search_user(self):
        """Step 4: Search user by email."""
        pass
    
    def test_05_delete_user(self):
        """Step 5: Delete the user."""
        pass


# =============================================================================
# BONUS: Custom Assertion Helpers
# =============================================================================

def assert_valid_user(user: User):
    """Custom assertion helper for User validation."""
    assert user.id > 0, "User ID must be positive"
    assert user.name, "User must have a name"
    assert validate_email(user.email), "User must have valid email"
    assert isinstance(user.created_at, datetime), "created_at must be datetime"


def test_using_custom_assertion():
    """Test using custom assertion helper."""
    repo = UserRepository()
    user = repo.create("Test User", "test@example.com")
    assert_valid_user(user)


# =============================================================================
# Run tests
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
