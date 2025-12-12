"""
Database Integration - Practice Problems
=========================================

These problems will help you master SQLAlchemy and database patterns.
Since we can't connect to a real database in these exercises, 
we'll use SQLite in-memory and mock patterns.

Run with: python practice_problems.py
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field
from enum import Enum


# =============================================================================
# SIMULATED DATABASE LAYER
# We'll create an in-memory "database" to practice patterns
# =============================================================================

class InMemoryDB:
    """Simple in-memory database simulation."""
    
    def __init__(self):
        self.tables: Dict[str, Dict[int, dict]] = {}
        self.sequences: Dict[str, int] = {}
    
    def create_table(self, name: str):
        self.tables[name] = {}
        self.sequences[name] = 1
    
    def insert(self, table: str, data: dict) -> dict:
        if table not in self.tables:
            self.create_table(table)
        
        id = self.sequences[table]
        self.sequences[table] += 1
        
        record = {"id": id, **data, "created_at": datetime.utcnow()}
        self.tables[table][id] = record
        return record.copy()
    
    def find_by_id(self, table: str, id: int) -> Optional[dict]:
        return self.tables.get(table, {}).get(id)
    
    def find_all(self, table: str) -> List[dict]:
        return list(self.tables.get(table, {}).values())
    
    def find_where(self, table: str, **conditions) -> List[dict]:
        results = []
        for record in self.tables.get(table, {}).values():
            match = all(record.get(k) == v for k, v in conditions.items())
            if match:
                results.append(record.copy())
        return results
    
    def update(self, table: str, id: int, data: dict) -> Optional[dict]:
        if table in self.tables and id in self.tables[table]:
            self.tables[table][id].update(data)
            self.tables[table][id]["updated_at"] = datetime.utcnow()
            return self.tables[table][id].copy()
        return None
    
    def delete(self, table: str, id: int) -> bool:
        if table in self.tables and id in self.tables[table]:
            del self.tables[table][id]
            return True
        return False
    
    def count(self, table: str) -> int:
        return len(self.tables.get(table, {}))
    
    def clear(self, table: str = None):
        if table:
            self.tables[table] = {}
            self.sequences[table] = 1
        else:
            self.tables = {}
            self.sequences = {}


# Global database instance for exercises
db = InMemoryDB()


# =============================================================================
# PROBLEM 1: Basic Repository Pattern
# =============================================================================

class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BANNED = "banned"


class UserRepository:
    """
    Repository for User CRUD operations.
    
    Implement the repository pattern for user management.
    
    Example:
        >>> repo = UserRepository(db)
        >>> user = repo.create("john@example.com", "John")
        >>> user["email"]
        'john@example.com'
    """
    
    TABLE = "users"
    
    def __init__(self, database: InMemoryDB):
        self.db = database
    
    def create(self, email: str, name: str, status: UserStatus = UserStatus.ACTIVE) -> dict:
        """
        Create a new user.
        
        Should validate:
        - Email is not empty
        - Email is unique (check existing users)
        
        Raises:
            ValueError: If validation fails
        """
        # Your solution here
        pass
    
    def get_by_id(self, user_id: int) -> Optional[dict]:
        """Get user by ID, return None if not found."""
        # Your solution here
        pass
    
    def get_by_email(self, email: str) -> Optional[dict]:
        """Get user by email, return None if not found."""
        # Your solution here
        pass
    
    def get_all(self, status: Optional[UserStatus] = None) -> List[dict]:
        """
        Get all users, optionally filtered by status.
        """
        # Your solution here
        pass
    
    def update(self, user_id: int, **kwargs) -> Optional[dict]:
        """
        Update user fields.
        
        Only update provided fields.
        Return None if user not found.
        """
        # Your solution here
        pass
    
    def delete(self, user_id: int) -> bool:
        """Delete user, return True if deleted, False if not found."""
        # Your solution here
        pass
    
    def soft_delete(self, user_id: int) -> Optional[dict]:
        """
        Soft delete - set status to INACTIVE and add deleted_at timestamp.
        Return updated user or None if not found.
        """
        # Your solution here
        pass


# =============================================================================
# PROBLEM 2: Repository with Relationships
# =============================================================================

class PostRepository:
    """
    Repository for Post CRUD with author relationship.
    
    Posts belong to users (author_id foreign key).
    
    Example:
        >>> post_repo = PostRepository(db, user_repo)
        >>> post = post_repo.create(title="Hello", author_id=1)
    """
    
    TABLE = "posts"
    
    def __init__(self, database: InMemoryDB, user_repo: UserRepository):
        self.db = database
        self.user_repo = user_repo
    
    def create(
        self,
        title: str,
        content: str = "",
        author_id: int = None,
        published: bool = False
    ) -> dict:
        """
        Create a new post.
        
        Should validate:
        - Title is not empty
        - Author exists (if author_id provided)
        
        Raises:
            ValueError: If validation fails
        """
        # Your solution here
        pass
    
    def get_by_id(self, post_id: int, include_author: bool = False) -> Optional[dict]:
        """
        Get post by ID.
        
        If include_author is True, add 'author' field with user data.
        """
        # Your solution here
        pass
    
    def get_by_author(self, author_id: int) -> List[dict]:
        """Get all posts by a specific author."""
        # Your solution here
        pass
    
    def get_published(self) -> List[dict]:
        """Get all published posts."""
        # Your solution here
        pass
    
    def publish(self, post_id: int) -> Optional[dict]:
        """Publish a post (set published=True, add published_at timestamp)."""
        # Your solution here
        pass
    
    def get_with_authors(self) -> List[dict]:
        """Get all posts with author data included."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 3: Query Builder Pattern
# =============================================================================

class QueryBuilder:
    """
    Fluent query builder for filtering and sorting.
    
    Example:
        >>> builder = QueryBuilder(db, "users")
        >>> users = builder.where("status", "active").order_by("name").limit(10).execute()
    """
    
    def __init__(self, database: InMemoryDB, table: str):
        self.db = database
        self.table = table
        self._conditions: Dict[str, Any] = {}
        self._order_field: Optional[str] = None
        self._order_desc: bool = False
        self._limit_value: Optional[int] = None
        self._offset_value: int = 0
    
    def where(self, field: str, value: Any) -> "QueryBuilder":
        """Add a filter condition."""
        # Your solution here
        pass
    
    def where_not(self, field: str, value: Any) -> "QueryBuilder":
        """Add a not-equal condition."""
        # Your solution here
        pass
    
    def order_by(self, field: str, desc: bool = False) -> "QueryBuilder":
        """Set ordering."""
        # Your solution here
        pass
    
    def limit(self, count: int) -> "QueryBuilder":
        """Set result limit."""
        # Your solution here
        pass
    
    def offset(self, count: int) -> "QueryBuilder":
        """Set result offset."""
        # Your solution here
        pass
    
    def execute(self) -> List[dict]:
        """Execute the query and return results."""
        # Your solution here
        pass
    
    def first(self) -> Optional[dict]:
        """Execute and return first result."""
        # Your solution here
        pass
    
    def count(self) -> int:
        """Execute and return count of matching records."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 4: Unit of Work Pattern
# =============================================================================

class UnitOfWork:
    """
    Unit of Work pattern for transaction management.
    
    Collects operations and commits them together.
    Can rollback all operations if something fails.
    
    Example:
        >>> uow = UnitOfWork(db)
        >>> uow.add("users", {"email": "test@example.com", "name": "Test"})
        >>> uow.add("posts", {"title": "Hello", "author_id": 1})
        >>> uow.commit()  # All or nothing
    """
    
    def __init__(self, database: InMemoryDB):
        self.db = database
        self._operations: List[tuple] = []  # (operation, table, data)
        self._committed = False
    
    def add(self, table: str, data: dict) -> "UnitOfWork":
        """Queue an insert operation."""
        # Your solution here
        pass
    
    def update(self, table: str, id: int, data: dict) -> "UnitOfWork":
        """Queue an update operation."""
        # Your solution here
        pass
    
    def delete(self, table: str, id: int) -> "UnitOfWork":
        """Queue a delete operation."""
        # Your solution here
        pass
    
    def commit(self) -> List[dict]:
        """
        Execute all queued operations.
        
        Returns list of results for insert/update operations.
        
        If any operation fails, should rollback all changes.
        """
        # Your solution here
        pass
    
    def rollback(self):
        """Clear all pending operations."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 5: Pagination Helper
# =============================================================================

@dataclass
class PaginatedResult:
    """Paginated query result."""
    items: List[dict]
    total: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


def paginate(
    database: InMemoryDB,
    table: str,
    page: int = 1,
    page_size: int = 10,
    filters: Dict[str, Any] = None,
    order_by: str = None,
    order_desc: bool = False
) -> PaginatedResult:
    """
    Paginate query results.
    
    Args:
        database: Database instance
        table: Table name
        page: Page number (1-indexed)
        page_size: Items per page
        filters: Filter conditions
        order_by: Field to sort by
        order_desc: Sort descending
        
    Returns:
        PaginatedResult with items and pagination info
        
    Example:
        >>> result = paginate(db, "users", page=2, page_size=10)
        >>> result.has_next
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 6: Search and Filter
# =============================================================================

def search_users(
    database: InMemoryDB,
    query: str = None,
    status: UserStatus = None,
    created_after: datetime = None,
    created_before: datetime = None,
    order_by: str = "created_at",
    order_desc: bool = True
) -> List[dict]:
    """
    Advanced search for users.
    
    Args:
        database: Database instance
        query: Search term (matches name or email, case-insensitive)
        status: Filter by status
        created_after: Filter by created_at > this date
        created_before: Filter by created_at < this date
        order_by: Field to sort by
        order_desc: Sort descending
        
    Returns:
        List of matching users
        
    Example:
        >>> users = search_users(db, query="john", status=UserStatus.ACTIVE)
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 7: Aggregate Functions
# =============================================================================

def get_user_statistics(database: InMemoryDB) -> dict:
    """
    Calculate user statistics.
    
    Returns:
        Dictionary with:
        - total_users: int
        - users_by_status: dict mapping status to count
        - newest_user: dict or None
        - oldest_user: dict or None
        
    Example:
        >>> stats = get_user_statistics(db)
        >>> stats["total_users"]
        10
    """
    # Your solution here
    pass


def get_post_statistics(database: InMemoryDB) -> dict:
    """
    Calculate post statistics.
    
    Returns:
        Dictionary with:
        - total_posts: int
        - published_posts: int
        - draft_posts: int
        - posts_by_author: dict mapping author_id to count
        - most_prolific_author: dict with author_id and post_count
        
    Example:
        >>> stats = get_post_statistics(db)
        >>> stats["published_posts"]
        5
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 8: Data Seeder
# =============================================================================

def seed_database(database: InMemoryDB, num_users: int = 10, posts_per_user: int = 3):
    """
    Seed database with test data.
    
    Creates:
    - num_users users with random statuses
    - posts_per_user posts for each user
    
    User emails should be: user1@example.com, user2@example.com, etc.
    Post titles should be: Post 1 by User 1, Post 2 by User 1, etc.
    
    Example:
        >>> seed_database(db, num_users=5, posts_per_user=2)
        >>> db.count("users")
        5
        >>> db.count("posts")
        10
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 9: Bulk Operations
# =============================================================================

def bulk_create_users(database: InMemoryDB, users_data: List[dict]) -> List[dict]:
    """
    Create multiple users in bulk.
    
    Should validate all users before creating any.
    If any validation fails, don't create any users.
    
    Args:
        database: Database instance
        users_data: List of dicts with 'email' and 'name' keys
        
    Returns:
        List of created user records
        
    Raises:
        ValueError: If any user data is invalid
        
    Example:
        >>> users = bulk_create_users(db, [
        ...     {"email": "a@b.com", "name": "A"},
        ...     {"email": "c@d.com", "name": "C"}
        ... ])
        >>> len(users)
        2
    """
    # Your solution here
    pass


def bulk_update_status(
    database: InMemoryDB,
    user_ids: List[int],
    new_status: UserStatus
) -> int:
    """
    Update status for multiple users.
    
    Returns count of updated users.
    
    Example:
        >>> count = bulk_update_status(db, [1, 2, 3], UserStatus.INACTIVE)
        >>> count
        3
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 10: Database Migration Simulation
# =============================================================================

def migrate_add_field(
    database: InMemoryDB,
    table: str,
    field_name: str,
    default_value: Any
) -> int:
    """
    Add a new field to all existing records.
    
    Returns count of updated records.
    
    Example:
        >>> count = migrate_add_field(db, "users", "is_verified", False)
        >>> db.find_by_id("users", 1)["is_verified"]
        False
    """
    # Your solution here
    pass


def migrate_rename_field(
    database: InMemoryDB,
    table: str,
    old_name: str,
    new_name: str
) -> int:
    """
    Rename a field in all existing records.
    
    Returns count of updated records.
    
    Example:
        >>> migrate_rename_field(db, "users", "name", "full_name")
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 11: Data Export
# =============================================================================

def export_to_dict(database: InMemoryDB, table: str) -> List[dict]:
    """
    Export table data to list of dicts.
    
    Should:
    - Convert datetime objects to ISO format strings
    - Convert enum values to strings
    """
    # Your solution here
    pass


def export_to_csv_string(database: InMemoryDB, table: str) -> str:
    """
    Export table data to CSV format string.
    
    First row should be headers.
    
    Example:
        >>> csv = export_to_csv_string(db, "users")
        >>> csv.startswith("id,email,name")
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 12: Caching Layer
# =============================================================================

class CachedRepository:
    """
    Repository with caching layer.
    
    Caches individual records by ID for faster repeated access.
    
    Example:
        >>> repo = CachedRepository(db, "users")
        >>> user = repo.get(1)  # From DB
        >>> user = repo.get(1)  # From cache
    """
    
    def __init__(self, database: InMemoryDB, table: str, ttl_seconds: int = 60):
        self.db = database
        self.table = table
        self.ttl_seconds = ttl_seconds
        self._cache: Dict[int, tuple] = {}  # id -> (data, expires_at)
    
    def get(self, id: int) -> Optional[dict]:
        """Get by ID, using cache if available and not expired."""
        # Your solution here
        pass
    
    def set(self, id: int, data: dict):
        """Add/update item in cache."""
        # Your solution here
        pass
    
    def invalidate(self, id: int):
        """Remove item from cache."""
        # Your solution here
        pass
    
    def invalidate_all(self):
        """Clear entire cache."""
        # Your solution here
        pass
    
    def get_cache_stats(self) -> dict:
        """Return cache hit/miss statistics."""
        # Your solution here
        pass


# =============================================================================
# TEST RUNNER
# =============================================================================

def run_tests():
    """Run basic tests."""
    print("Running database integration tests...\n")
    global db
    
    # Test 1: User Repository
    print("Test 1: UserRepository")
    try:
        db.clear()
        repo = UserRepository(db)
        user = repo.create("test@example.com", "Test User")
        assert user is not None and user["email"] == "test@example.com"
        
        found = repo.get_by_id(user["id"])
        assert found is not None
        
        found = repo.get_by_email("test@example.com")
        assert found is not None
        
        all_users = repo.get_all()
        assert len(all_users) == 1
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 2: Post Repository
    print("Test 2: PostRepository")
    try:
        db.clear()
        user_repo = UserRepository(db)
        post_repo = PostRepository(db, user_repo)
        
        user = user_repo.create("author@example.com", "Author")
        post = post_repo.create("My Post", "Content", author_id=user["id"])
        
        assert post is not None and post["title"] == "My Post"
        
        post_with_author = post_repo.get_by_id(post["id"], include_author=True)
        assert "author" in post_with_author
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 3: Query Builder
    print("Test 3: QueryBuilder")
    try:
        db.clear()
        repo = UserRepository(db)
        repo.create("a@test.com", "Alice", UserStatus.ACTIVE)
        repo.create("b@test.com", "Bob", UserStatus.INACTIVE)
        repo.create("c@test.com", "Charlie", UserStatus.ACTIVE)
        
        builder = QueryBuilder(db, "users")
        active = builder.where("status", UserStatus.ACTIVE).execute()
        assert len(active) == 2
        
        builder = QueryBuilder(db, "users")
        first = builder.order_by("name").first()
        assert first["name"] == "Alice"
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 4: Unit of Work
    print("Test 4: UnitOfWork")
    try:
        db.clear()
        uow = UnitOfWork(db)
        uow.add("users", {"email": "test@test.com", "name": "Test"})
        results = uow.commit()
        
        assert len(results) == 1
        assert db.count("users") == 1
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 5: Pagination
    print("Test 5: Pagination")
    try:
        db.clear()
        repo = UserRepository(db)
        for i in range(25):
            repo.create(f"user{i}@test.com", f"User {i}")
        
        result = paginate(db, "users", page=1, page_size=10)
        assert result.total == 25
        assert len(result.items) == 10
        assert result.total_pages == 3
        assert result.has_next == True
        assert result.has_prev == False
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 6: Search
    print("Test 6: Search")
    try:
        db.clear()
        repo = UserRepository(db)
        repo.create("john@test.com", "John Doe", UserStatus.ACTIVE)
        repo.create("jane@test.com", "Jane Doe", UserStatus.ACTIVE)
        repo.create("bob@test.com", "Bob Smith", UserStatus.INACTIVE)
        
        results = search_users(db, query="doe")
        assert len(results) == 2
        
        results = search_users(db, status=UserStatus.INACTIVE)
        assert len(results) == 1
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 7: Statistics
    print("Test 7: Statistics")
    try:
        db.clear()
        repo = UserRepository(db)
        repo.create("a@test.com", "A", UserStatus.ACTIVE)
        repo.create("b@test.com", "B", UserStatus.INACTIVE)
        
        stats = get_user_statistics(db)
        assert stats["total_users"] == 2
        assert UserStatus.ACTIVE in stats["users_by_status"]
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 8: Seeder
    print("Test 8: Seeder")
    try:
        db.clear()
        seed_database(db, num_users=5, posts_per_user=2)
        
        assert db.count("users") == 5
        assert db.count("posts") == 10
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 9: Bulk Operations
    print("Test 9: Bulk Operations")
    try:
        db.clear()
        users = bulk_create_users(db, [
            {"email": "a@test.com", "name": "A"},
            {"email": "b@test.com", "name": "B"}
        ])
        assert len(users) == 2
        
        count = bulk_update_status(db, [1, 2], UserStatus.INACTIVE)
        assert count == 2
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 10: Migrations
    print("Test 10: Migrations")
    try:
        db.clear()
        repo = UserRepository(db)
        repo.create("test@test.com", "Test")
        
        count = migrate_add_field(db, "users", "is_verified", False)
        assert count == 1
        
        user = db.find_by_id("users", 1)
        assert user["is_verified"] == False
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 11: Export
    print("Test 11: Export")
    try:
        db.clear()
        repo = UserRepository(db)
        repo.create("test@test.com", "Test")
        
        exported = export_to_dict(db, "users")
        assert len(exported) == 1
        
        csv = export_to_csv_string(db, "users")
        assert "test@test.com" in csv
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 12: Cached Repository
    print("Test 12: CachedRepository")
    try:
        db.clear()
        db.insert("users", {"email": "test@test.com", "name": "Test"})
        
        cached_repo = CachedRepository(db, "users")
        user1 = cached_repo.get(1)  # From DB
        user2 = cached_repo.get(1)  # From cache
        
        assert user1 == user2
        
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    print("\n" + "=" * 50)
    print("Tests complete! Implement the functions and run again.")


if __name__ == "__main__":
    run_tests()
