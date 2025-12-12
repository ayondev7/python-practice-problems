"""
Backend Utilities - Practice Problems
=====================================

These problems focus on utilities you'll use constantly in API development.
Complete each function according to its docstring.

Run tests with: python -m pytest practice_problems.py -v
Or run file directly: python practice_problems.py
"""

import json
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
import re
import hashlib
import uuid


# =============================================================================
# PROBLEM 1: JSON Serialization with Custom Types
# =============================================================================
def serialize_user_data(user: dict) -> str:
    """
    Serialize a user dictionary to JSON string.
    
    The user dict may contain datetime objects that need to be converted
    to ISO format strings.
    
    Args:
        user: Dictionary containing user data, may have datetime values
        
    Returns:
        JSON string representation
        
    Example:
        >>> from datetime import datetime
        >>> user = {"name": "John", "created_at": datetime(2024, 1, 15, 10, 30)}
        >>> result = serialize_user_data(user)
        >>> "2024-01-15" in result
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 2: Environment Variable Parser
# =============================================================================
def parse_env_file(content: str) -> dict:
    """
    Parse environment file content into a dictionary.
    
    Rules:
    - Each line is KEY=VALUE format
    - Lines starting with # are comments (skip them)
    - Empty lines should be skipped
    - Strip whitespace from keys and values
    - Handle values with = signs (only split on first =)
    
    Args:
        content: String content of .env file
        
    Returns:
        Dictionary of environment variables
        
    Example:
        >>> content = '''
        ... # Database config
        ... DATABASE_URL=postgres://localhost:5432/db
        ... DEBUG=true
        ... SECRET_KEY=abc=123=xyz
        ... '''
        >>> result = parse_env_file(content)
        >>> result["DATABASE_URL"]
        'postgres://localhost:5432/db'
        >>> result["SECRET_KEY"]
        'abc=123=xyz'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 3: Date Range Checker
# =============================================================================
def is_within_date_range(
    check_date: datetime,
    start_date: datetime,
    end_date: datetime,
    inclusive: bool = True
) -> bool:
    """
    Check if a date falls within a given range.
    
    Args:
        check_date: The date to check
        start_date: Start of the range
        end_date: End of the range
        inclusive: If True, include start and end dates in range
        
    Returns:
        True if check_date is within range
        
    Example:
        >>> start = datetime(2024, 1, 1)
        >>> end = datetime(2024, 12, 31)
        >>> is_within_date_range(datetime(2024, 6, 15), start, end)
        True
        >>> is_within_date_range(datetime(2023, 12, 31), start, end)
        False
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 4: Token Expiration Calculator
# =============================================================================
def calculate_token_expiry(
    created_at: datetime,
    duration_minutes: int = 60
) -> dict:
    """
    Calculate token expiration details.
    
    Args:
        created_at: When the token was created
        duration_minutes: How long the token is valid
        
    Returns:
        Dictionary with:
        - expires_at: datetime when token expires
        - expires_in_seconds: seconds until expiration from now
        - is_expired: boolean if token is already expired
        
    Example:
        >>> created = datetime.now() - timedelta(minutes=30)
        >>> result = calculate_token_expiry(created, duration_minutes=60)
        >>> result["is_expired"]
        False
        >>> result["expires_in_seconds"] > 0
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 5: UUID Validation and Formatting
# =============================================================================
def process_uuid(value: str) -> dict:
    """
    Validate and process a UUID string.
    
    Args:
        value: String that might be a UUID (with or without dashes)
        
    Returns:
        Dictionary with:
        - is_valid: boolean
        - formatted: UUID with dashes (or None if invalid)
        - hex: UUID without dashes (or None if invalid)
        - version: UUID version number (or None if invalid)
        
    Example:
        >>> result = process_uuid("550e8400-e29b-41d4-a716-446655440000")
        >>> result["is_valid"]
        True
        >>> result["version"]
        4
        >>> result = process_uuid("invalid")
        >>> result["is_valid"]
        False
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 6: Email Validator with Detailed Errors
# =============================================================================
def validate_email(email: str) -> dict:
    """
    Validate an email address and return detailed results.
    
    Validation rules:
    - Must have exactly one @ symbol
    - Local part (before @) must be 1-64 characters
    - Domain part (after @) must have at least one dot
    - No spaces allowed
    - Must match basic email pattern
    
    Args:
        email: Email address to validate
        
    Returns:
        Dictionary with:
        - is_valid: boolean
        - errors: list of validation error messages
        - normalized: lowercase trimmed email (or None if invalid)
        
    Example:
        >>> result = validate_email("John.Doe@Example.COM")
        >>> result["is_valid"]
        True
        >>> result["normalized"]
        'john.doe@example.com'
        >>> result = validate_email("invalid@email")
        >>> result["is_valid"]
        False
        >>> "domain" in result["errors"][0].lower()
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 7: Slug Generator
# =============================================================================
def generate_slug(title: str, max_length: int = 50) -> str:
    """
    Generate a URL-friendly slug from a title.
    
    Rules:
    - Convert to lowercase
    - Replace spaces and underscores with hyphens
    - Remove special characters (keep only letters, numbers, hyphens)
    - Remove consecutive hyphens
    - Trim hyphens from start and end
    - Truncate to max_length (but don't cut words in half)
    
    Args:
        title: Original title string
        max_length: Maximum length of slug
        
    Returns:
        URL-friendly slug
        
    Example:
        >>> generate_slug("Hello World! This is a Test")
        'hello-world-this-is-a-test'
        >>> generate_slug("Python 3.12: What's New?")
        'python-312-whats-new'
        >>> generate_slug("Very Long Title " * 10, max_length=20)
        'very-long-title'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 8: Password Strength Checker
# =============================================================================
def check_password_strength(password: str) -> dict:
    """
    Check password strength and return detailed analysis.
    
    Scoring criteria (1 point each):
    - At least 8 characters
    - At least 12 characters (bonus)
    - Contains lowercase letter
    - Contains uppercase letter
    - Contains digit
    - Contains special character (!@#$%^&*()_+-=[]{}|;:,.<>?)
    - No common patterns (123, abc, password, qwerty)
    
    Strength levels:
    - 0-2: "weak"
    - 3-4: "fair"
    - 5-6: "strong"
    - 7: "very_strong"
    
    Args:
        password: Password to check
        
    Returns:
        Dictionary with:
        - score: integer 0-7
        - strength: string level
        - suggestions: list of improvement suggestions
        
    Example:
        >>> result = check_password_strength("password123")
        >>> result["strength"]
        'fair'
        >>> result = check_password_strength("MyP@ssw0rd!Strong")
        >>> result["strength"]
        'very_strong'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 9: Hash Generator
# =============================================================================
def generate_hashes(data: str) -> dict:
    """
    Generate multiple hash representations of input data.
    
    Args:
        data: String to hash
        
    Returns:
        Dictionary with:
        - md5: MD5 hash (32 chars)
        - sha256: SHA-256 hash (64 chars)
        - sha512: SHA-512 hash (128 chars)
        - short_hash: First 8 characters of SHA-256
        
    Example:
        >>> result = generate_hashes("hello")
        >>> len(result["md5"])
        32
        >>> len(result["sha256"])
        64
        >>> result["short_hash"]
        '2cf24dba'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 10: API Response Builder
# =============================================================================
def build_api_response(
    data: Any = None,
    message: str = "Success",
    status_code: int = 200,
    errors: List[str] = None,
    meta: dict = None
) -> dict:
    """
    Build a standardized API response structure.
    
    Args:
        data: Response payload
        message: Human-readable message
        status_code: HTTP status code
        errors: List of error messages (for error responses)
        meta: Additional metadata (pagination, etc.)
        
    Returns:
        Standardized response dictionary with:
        - success: boolean (True if status_code < 400)
        - status_code: integer
        - message: string
        - data: payload (None for errors)
        - errors: list (empty for success)
        - meta: dictionary (empty if not provided)
        - timestamp: ISO format string
        
    Example:
        >>> response = build_api_response(
        ...     data={"users": []},
        ...     meta={"page": 1, "total": 100}
        ... )
        >>> response["success"]
        True
        >>> response["meta"]["page"]
        1
        
        >>> error_response = build_api_response(
        ...     message="Not Found",
        ...     status_code=404,
        ...     errors=["User not found"]
        ... )
        >>> error_response["success"]
        False
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 11: Query Parameter Parser
# =============================================================================
def parse_query_params(query_string: str) -> dict:
    """
    Parse URL query parameters into a structured dictionary.
    
    Features:
    - Handle multiple values for same key (return as list)
    - URL decode values
    - Convert numeric strings to int/float
    - Convert 'true'/'false' to boolean
    - Handle empty values
    
    Args:
        query_string: Query string (without leading ?)
        
    Returns:
        Dictionary of parsed parameters
        
    Example:
        >>> params = parse_query_params("page=1&limit=10&active=true")
        >>> params["page"]
        1
        >>> params["active"]
        True
        
        >>> params = parse_query_params("tags=python&tags=api&tags=rest")
        >>> params["tags"]
        ['python', 'api', 'rest']
        
        >>> params = parse_query_params("search=hello%20world")
        >>> params["search"]
        'hello world'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 12: Rate Limit Checker
# =============================================================================
class RateLimiter:
    """
    Simple in-memory rate limiter.
    
    Implement a rate limiter that:
    - Tracks requests per client (by client_id)
    - Allows max_requests within window_seconds
    - Returns whether request is allowed
    - Provides remaining requests count
    
    Example:
        >>> limiter = RateLimiter(max_requests=3, window_seconds=60)
        >>> limiter.check("client1")["allowed"]
        True
        >>> limiter.check("client1")["remaining"]
        2
        >>> limiter.check("client1")["allowed"]
        True
        >>> limiter.check("client1")["allowed"]
        True
        >>> limiter.check("client1")["allowed"]
        False
        >>> limiter.check("client1")["remaining"]
        0
    """
    
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        """Initialize rate limiter with limits."""
        # Your solution here
        pass
    
    def check(self, client_id: str) -> dict:
        """
        Check if client can make a request.
        
        Returns:
            Dictionary with:
            - allowed: boolean
            - remaining: int (requests remaining in window)
            - reset_at: datetime (when window resets)
        """
        # Your solution here
        pass


# =============================================================================
# PROBLEM 13: Configuration Validator
# =============================================================================
def validate_config(config: dict, schema: dict) -> dict:
    """
    Validate a configuration dictionary against a schema.
    
    Schema format:
    {
        "field_name": {
            "type": "string" | "int" | "float" | "bool" | "list" | "dict",
            "required": True | False,
            "default": <default_value>,
            "min": <minimum for numbers>,
            "max": <maximum for numbers>,
            "choices": [<allowed values>]
        }
    }
    
    Args:
        config: Configuration dictionary to validate
        schema: Validation schema
        
    Returns:
        Dictionary with:
        - is_valid: boolean
        - errors: list of error messages
        - config: validated config with defaults applied
        
    Example:
        >>> schema = {
        ...     "port": {"type": "int", "required": True, "min": 1, "max": 65535},
        ...     "debug": {"type": "bool", "default": False},
        ...     "log_level": {"type": "string", "choices": ["DEBUG", "INFO", "ERROR"]}
        ... }
        >>> result = validate_config({"port": 8080}, schema)
        >>> result["is_valid"]
        True
        >>> result["config"]["debug"]
        False
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 14: Request Logger Formatter
# =============================================================================
def format_request_log(
    method: str,
    path: str,
    status_code: int,
    duration_ms: float,
    client_ip: str = None,
    user_id: int = None,
    request_id: str = None
) -> dict:
    """
    Format an HTTP request log entry.
    
    Args:
        method: HTTP method (GET, POST, etc.)
        path: Request path
        status_code: Response status code
        duration_ms: Request duration in milliseconds
        client_ip: Client IP address (optional)
        user_id: Authenticated user ID (optional)
        request_id: Unique request ID (optional, generate if missing)
        
    Returns:
        Dictionary with:
        - timestamp: ISO format
        - request_id: string (generated UUID if not provided)
        - method: uppercase string
        - path: string
        - status_code: int
        - duration_ms: float (rounded to 2 decimals)
        - status_category: "success" | "redirect" | "client_error" | "server_error"
        - client_ip: string or "unknown"
        - user_id: int or None
        - level: "INFO" | "WARN" | "ERROR" (based on status)
        
    Example:
        >>> log = format_request_log("get", "/api/users", 200, 45.6789)
        >>> log["method"]
        'GET'
        >>> log["status_category"]
        'success'
        >>> log["level"]
        'INFO'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 15: Simple Cache Implementation
# =============================================================================
class SimpleCache:
    """
    Simple in-memory cache with TTL support.
    
    Implement a cache that:
    - Stores key-value pairs
    - Supports TTL (time to live) per item
    - Returns None for expired/missing keys
    - Can clear expired items
    - Tracks hit/miss statistics
    
    Example:
        >>> cache = SimpleCache()
        >>> cache.set("user:1", {"name": "John"}, ttl_seconds=60)
        >>> cache.get("user:1")
        {'name': 'John'}
        >>> cache.get("nonexistent") is None
        True
        >>> cache.stats()["hits"]
        1
        >>> cache.stats()["misses"]
        1
    """
    
    def __init__(self):
        """Initialize the cache."""
        # Your solution here
        pass
    
    def set(self, key: str, value: Any, ttl_seconds: int = 300) -> None:
        """Store a value with optional TTL."""
        # Your solution here
        pass
    
    def get(self, key: str) -> Any:
        """Get a value, returns None if missing or expired."""
        # Your solution here
        pass
    
    def delete(self, key: str) -> bool:
        """Delete a key, returns True if existed."""
        # Your solution here
        pass
    
    def clear_expired(self) -> int:
        """Remove all expired items, returns count removed."""
        # Your solution here
        pass
    
    def stats(self) -> dict:
        """Return cache statistics."""
        # Your solution here
        pass


# =============================================================================
# TEST RUNNER
# =============================================================================
def run_tests():
    """Run basic tests on all functions."""
    print("Running tests...\n")
    
    # Test 1: JSON Serialization
    print("Test 1: serialize_user_data")
    try:
        user = {"name": "John", "created_at": datetime(2024, 1, 15, 10, 30)}
        result = serialize_user_data(user)
        assert result is not None, "Function returned None"
        assert "John" in result, "Name not in result"
        assert "2024" in result, "Date not serialized"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 2: Env Parser
    print("Test 2: parse_env_file")
    try:
        content = "# Comment\nKEY1=value1\nKEY2=val=ue2\n\nKEY3=value3"
        result = parse_env_file(content)
        assert result is not None, "Function returned None"
        assert result.get("KEY1") == "value1", "KEY1 not parsed"
        assert result.get("KEY2") == "val=ue2", "KEY2 with = not parsed"
        assert "Comment" not in str(result), "Comment was included"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 3: Date Range
    print("Test 3: is_within_date_range")
    try:
        start = datetime(2024, 1, 1)
        end = datetime(2024, 12, 31)
        assert is_within_date_range(datetime(2024, 6, 15), start, end) == True
        assert is_within_date_range(datetime(2023, 12, 31), start, end) == False
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 4: Token Expiry
    print("Test 4: calculate_token_expiry")
    try:
        created = datetime.now() - timedelta(minutes=30)
        result = calculate_token_expiry(created, duration_minutes=60)
        assert result is not None, "Function returned None"
        assert result.get("is_expired") == False, "Should not be expired"
        assert result.get("expires_in_seconds", 0) > 0, "Should have time remaining"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 5: UUID Processing
    print("Test 5: process_uuid")
    try:
        result = process_uuid("550e8400-e29b-41d4-a716-446655440000")
        assert result is not None, "Function returned None"
        assert result.get("is_valid") == True, "Valid UUID marked invalid"
        assert result.get("version") == 4, "Wrong version detected"
        
        invalid = process_uuid("invalid")
        assert invalid.get("is_valid") == False, "Invalid UUID marked valid"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 6: Email Validation
    print("Test 6: validate_email")
    try:
        result = validate_email("Test@Example.COM")
        assert result is not None, "Function returned None"
        assert result.get("is_valid") == True, "Valid email marked invalid"
        assert result.get("normalized") == "test@example.com", "Not normalized"
        
        invalid = validate_email("invalid")
        assert invalid.get("is_valid") == False, "Invalid email marked valid"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 7: Slug Generator
    print("Test 7: generate_slug")
    try:
        result = generate_slug("Hello World! This is a Test")
        assert result == "hello-world-this-is-a-test", f"Got: {result}"
        
        result = generate_slug("Python 3.12: What's New?")
        assert "python" in result and "new" in result, f"Got: {result}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 8: Password Strength
    print("Test 8: check_password_strength")
    try:
        weak = check_password_strength("123")
        assert weak.get("strength") == "weak", "Short password not weak"
        
        strong = check_password_strength("MyP@ssw0rd!Str")
        assert strong.get("strength") in ["strong", "very_strong"], "Strong password not recognized"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 9: Hash Generator
    print("Test 9: generate_hashes")
    try:
        result = generate_hashes("hello")
        assert result is not None, "Function returned None"
        assert len(result.get("md5", "")) == 32, "MD5 wrong length"
        assert len(result.get("sha256", "")) == 64, "SHA256 wrong length"
        assert result.get("short_hash") == result.get("sha256", "")[:8], "Short hash wrong"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 10: API Response Builder
    print("Test 10: build_api_response")
    try:
        success = build_api_response(data={"id": 1})
        assert success.get("success") == True, "Success response marked failed"
        
        error = build_api_response(status_code=404, errors=["Not found"])
        assert error.get("success") == False, "Error response marked success"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 11: Query Params
    print("Test 11: parse_query_params")
    try:
        result = parse_query_params("page=1&active=true")
        assert result.get("page") == 1, "Number not converted"
        assert result.get("active") == True, "Boolean not converted"
        
        multi = parse_query_params("tag=a&tag=b")
        assert multi.get("tag") == ["a", "b"], "Multiple values not handled"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 12: Rate Limiter
    print("Test 12: RateLimiter")
    try:
        limiter = RateLimiter(max_requests=2, window_seconds=60)
        r1 = limiter.check("client1")
        assert r1.get("allowed") == True, "First request not allowed"
        r2 = limiter.check("client1")
        assert r2.get("allowed") == True, "Second request not allowed"
        r3 = limiter.check("client1")
        assert r3.get("allowed") == False, "Third request should be blocked"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 13: Config Validator
    print("Test 13: validate_config")
    try:
        schema = {
            "port": {"type": "int", "required": True, "min": 1},
            "debug": {"type": "bool", "default": False}
        }
        result = validate_config({"port": 8080}, schema)
        assert result.get("is_valid") == True, "Valid config marked invalid"
        assert result.get("config", {}).get("debug") == False, "Default not applied"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 14: Request Log
    print("Test 14: format_request_log")
    try:
        log = format_request_log("get", "/api/users", 200, 45.678)
        assert log.get("method") == "GET", "Method not uppercase"
        assert log.get("status_category") == "success", "Wrong category"
        assert log.get("level") == "INFO", "Wrong level"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 15: Simple Cache
    print("Test 15: SimpleCache")
    try:
        cache = SimpleCache()
        cache.set("key1", "value1", ttl_seconds=60)
        assert cache.get("key1") == "value1", "Value not stored"
        assert cache.get("missing") is None, "Missing key not None"
        
        stats = cache.stats()
        assert stats.get("hits", 0) >= 1, "Hits not tracked"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    print("\n" + "=" * 50)
    print("Tests complete! Implement the functions and run again.")


if __name__ == "__main__":
    run_tests()
