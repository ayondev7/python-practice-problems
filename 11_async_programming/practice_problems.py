"""
Asynchronous Programming - Practice Problems
=============================================

These problems will help you master async/await in Python.
Understanding async is crucial for building performant FastAPI applications.

Run tests with: python practice_problems.py
"""

import asyncio
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime


# =============================================================================
# PROBLEM 1: Basic Async Function
# =============================================================================
async def delayed_greeting(name: str, delay: float = 1.0) -> str:
    """
    Return a greeting after a specified delay.
    
    Args:
        name: Name to greet
        delay: Seconds to wait before returning
        
    Returns:
        Greeting string
        
    Example:
        >>> import asyncio
        >>> asyncio.run(delayed_greeting("John", 0.1))
        'Hello, John!'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 2: Concurrent Execution
# =============================================================================
async def fetch_all_users(user_ids: List[int]) -> List[Dict]:
    """
    Fetch multiple users concurrently.
    
    Simulate fetching users from an API. Each fetch takes 0.5 seconds.
    All fetches should happen concurrently, so fetching 5 users
    should take ~0.5 seconds total, not ~2.5 seconds.
    
    Args:
        user_ids: List of user IDs to fetch
        
    Returns:
        List of user dictionaries with 'id' and 'name' keys
        
    Example:
        >>> import asyncio
        >>> users = asyncio.run(fetch_all_users([1, 2, 3]))
        >>> len(users)
        3
        >>> users[0]['id']
        1
    """
    async def fetch_user(user_id: int) -> Dict:
        await asyncio.sleep(0.5)  # Simulate API delay
        return {"id": user_id, "name": f"User {user_id}"}
    
    # Your solution here - fetch all users concurrently
    pass


# =============================================================================
# PROBLEM 3: Sequential vs Concurrent Timer
# =============================================================================
async def measure_execution_time(tasks: List[Callable], concurrent: bool = True) -> Dict:
    """
    Execute async tasks and measure time taken.
    
    Args:
        tasks: List of async callables (no arguments)
        concurrent: If True, run concurrently; if False, run sequentially
        
    Returns:
        Dictionary with:
        - results: list of results from each task
        - duration: total seconds taken
        - mode: "concurrent" or "sequential"
        
    Example:
        >>> async def task1(): await asyncio.sleep(0.1); return 1
        >>> async def task2(): await asyncio.sleep(0.1); return 2
        >>> result = asyncio.run(measure_execution_time([task1, task2], concurrent=True))
        >>> result["duration"] < 0.2  # Should be ~0.1, not ~0.2
        True
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 4: Async Timeout Handler
# =============================================================================
async def fetch_with_timeout(
    async_func: Callable,
    timeout_seconds: float,
    default_value: Any = None
) -> Any:
    """
    Execute an async function with a timeout.
    
    If the function takes longer than timeout_seconds, return default_value
    instead of raising an exception.
    
    Args:
        async_func: Async callable to execute
        timeout_seconds: Maximum time to wait
        default_value: Value to return on timeout
        
    Returns:
        Result of async_func or default_value on timeout
        
    Example:
        >>> async def slow(): await asyncio.sleep(5); return "done"
        >>> asyncio.run(fetch_with_timeout(slow, 0.1, "timeout"))
        'timeout'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 5: Rate Limited Fetcher
# =============================================================================
class RateLimitedFetcher:
    """
    Fetcher that limits concurrent requests.
    
    Example:
        >>> fetcher = RateLimitedFetcher(max_concurrent=2)
        >>> async def test():
        ...     results = await fetcher.fetch_all(["url1", "url2", "url3", "url4"])
        ...     return len(results)
        >>> asyncio.run(test())
        4
    """
    
    def __init__(self, max_concurrent: int = 3):
        """Initialize with max concurrent requests."""
        # Your solution here
        pass
    
    async def fetch_one(self, url: str) -> Dict:
        """
        Fetch a single URL (simulated).
        
        Should respect the concurrency limit.
        """
        # Your solution here
        pass
    
    async def fetch_all(self, urls: List[str]) -> List[Dict]:
        """
        Fetch all URLs, respecting concurrency limit.
        """
        # Your solution here
        pass


# =============================================================================
# PROBLEM 6: Async Retry Mechanism
# =============================================================================
async def retry_async(
    async_func: Callable,
    max_retries: int = 3,
    delay: float = 1.0,
    backoff: float = 2.0
) -> Any:
    """
    Retry an async function with exponential backoff.
    
    Args:
        async_func: Async callable that might fail
        max_retries: Maximum number of attempts
        delay: Initial delay between retries in seconds
        backoff: Multiplier for delay after each retry
        
    Returns:
        Result of async_func if successful
        
    Raises:
        Exception: The last exception if all retries fail
        
    Example:
        >>> attempt = 0
        >>> async def flaky():
        ...     global attempt
        ...     attempt += 1
        ...     if attempt < 3:
        ...         raise ValueError("Try again")
        ...     return "success"
        >>> asyncio.run(retry_async(flaky, max_retries=5, delay=0.1))
        'success'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 7: Async Event Emitter
# =============================================================================
class AsyncEventEmitter:
    """
    Simple async event emitter pattern.
    
    Example:
        >>> emitter = AsyncEventEmitter()
        >>> results = []
        >>> async def handler(data):
        ...     results.append(data)
        >>> emitter.on("test", handler)
        >>> async def test():
        ...     await emitter.emit("test", "hello")
        ...     return results
        >>> asyncio.run(test())
        ['hello']
    """
    
    def __init__(self):
        """Initialize event emitter."""
        # Your solution here
        pass
    
    def on(self, event: str, handler: Callable) -> None:
        """Register an async handler for an event."""
        # Your solution here
        pass
    
    def off(self, event: str, handler: Callable) -> None:
        """Remove a handler for an event."""
        # Your solution here
        pass
    
    async def emit(self, event: str, data: Any = None) -> None:
        """Emit an event to all registered handlers."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 8: Async Cache with TTL
# =============================================================================
class AsyncCache:
    """
    Async-friendly cache with TTL support.
    
    Example:
        >>> cache = AsyncCache()
        >>> async def test():
        ...     await cache.set("key", "value", ttl=60)
        ...     return await cache.get("key")
        >>> asyncio.run(test())
        'value'
    """
    
    def __init__(self):
        """Initialize the cache."""
        # Your solution here
        pass
    
    async def get(self, key: str) -> Optional[Any]:
        """Get a value from cache."""
        # Your solution here
        pass
    
    async def set(self, key: str, value: Any, ttl: int = 300) -> None:
        """Set a value in cache with TTL."""
        # Your solution here
        pass
    
    async def get_or_set(self, key: str, factory: Callable, ttl: int = 300) -> Any:
        """
        Get from cache, or call factory to set and return value.
        
        This is useful for caching expensive async operations.
        """
        # Your solution here
        pass


# =============================================================================
# PROBLEM 9: Async Queue Processor
# =============================================================================
class AsyncQueueProcessor:
    """
    Process items from a queue with multiple workers.
    
    Example:
        >>> processor = AsyncQueueProcessor(num_workers=2)
        >>> processed = []
        >>> async def handler(item):
        ...     processed.append(item * 2)
        >>> async def test():
        ...     await processor.start(handler)
        ...     await processor.enqueue(1)
        ...     await processor.enqueue(2)
        ...     await processor.stop()
        ...     return sorted(processed)
        >>> asyncio.run(test())
        [2, 4]
    """
    
    def __init__(self, num_workers: int = 3):
        """Initialize the queue processor."""
        # Your solution here
        pass
    
    async def enqueue(self, item: Any) -> None:
        """Add an item to the queue."""
        # Your solution here
        pass
    
    async def start(self, handler: Callable) -> None:
        """Start worker tasks."""
        # Your solution here
        pass
    
    async def stop(self) -> None:
        """Stop all workers gracefully."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 10: Async Context Manager
# =============================================================================
class AsyncDatabasePool:
    """
    Simulated async database connection pool.
    
    Implement as an async context manager.
    
    Example:
        >>> async def test():
        ...     async with AsyncDatabasePool(max_connections=5) as pool:
        ...         result = await pool.execute("SELECT 1")
        ...         return result
        >>> asyncio.run(test())
        {'query': 'SELECT 1', 'result': 'success'}
    """
    
    def __init__(self, max_connections: int = 10):
        """Initialize the pool."""
        # Your solution here
        pass
    
    async def __aenter__(self):
        """Enter async context - connect to database."""
        # Your solution here
        pass
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Exit async context - close connections."""
        # Your solution here
        pass
    
    async def execute(self, query: str) -> Dict:
        """Execute a query."""
        # Your solution here
        pass


# =============================================================================
# PROBLEM 11: Parallel Map
# =============================================================================
async def parallel_map(
    func: Callable,
    items: List[Any],
    max_concurrent: int = 5
) -> List[Any]:
    """
    Apply an async function to items in parallel with limited concurrency.
    
    Like Promise.all but with concurrency limit.
    
    Args:
        func: Async function to apply to each item
        items: List of items to process
        max_concurrent: Maximum number of concurrent operations
        
    Returns:
        List of results in the same order as input items
        
    Example:
        >>> async def double(x):
        ...     await asyncio.sleep(0.1)
        ...     return x * 2
        >>> asyncio.run(parallel_map(double, [1, 2, 3, 4, 5], max_concurrent=2))
        [2, 4, 6, 8, 10]
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 12: Async Generator
# =============================================================================
async def paginated_fetch(
    total_items: int,
    page_size: int = 10
) -> "AsyncGenerator[List[Dict], None]":
    """
    Async generator that yields pages of data.
    
    Simulates paginated API responses.
    
    Args:
        total_items: Total number of items to fetch
        page_size: Items per page
        
    Yields:
        Lists of item dictionaries
        
    Example:
        >>> async def test():
        ...     pages = []
        ...     async for page in paginated_fetch(25, page_size=10):
        ...         pages.append(len(page))
        ...     return pages
        >>> asyncio.run(test())
        [10, 10, 5]
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 13: First Completed
# =============================================================================
async def race(tasks: List[Callable]) -> Any:
    """
    Return the result of the first task to complete.
    
    Like Promise.race() in JavaScript.
    Cancel all other tasks once one completes.
    
    Args:
        tasks: List of async callables
        
    Returns:
        Result of first completed task
        
    Example:
        >>> async def fast(): await asyncio.sleep(0.1); return "fast"
        >>> async def slow(): await asyncio.sleep(1); return "slow"
        >>> asyncio.run(race([slow, fast]))
        'fast'
    """
    # Your solution here
    pass


# =============================================================================
# PROBLEM 14: Debounced Async Function
# =============================================================================
class AsyncDebouncer:
    """
    Debounce async function calls.
    
    Only execute the function after no calls have been made for `delay` seconds.
    
    Example:
        >>> debouncer = AsyncDebouncer(delay=0.2)
        >>> call_count = 0
        >>> async def expensive():
        ...     global call_count
        ...     call_count += 1
        ...     return call_count
        >>> async def test():
        ...     # Rapid calls - only last should execute
        ...     tasks = [debouncer.call(expensive) for _ in range(5)]
        ...     await asyncio.sleep(0.3)
        ...     return call_count
        >>> asyncio.run(test())
        1
    """
    
    def __init__(self, delay: float = 0.5):
        """Initialize debouncer."""
        # Your solution here
        pass
    
    async def call(self, func: Callable) -> Optional[Any]:
        """
        Call function with debouncing.
        
        Returns None if debounced, result if executed.
        """
        # Your solution here
        pass


# =============================================================================
# PROBLEM 15: Async Pipeline
# =============================================================================
class AsyncPipeline:
    """
    Chain async operations into a pipeline.
    
    Example:
        >>> pipeline = AsyncPipeline()
        >>> async def add_one(x): return x + 1
        >>> async def double(x): return x * 2
        >>> async def to_string(x): return str(x)
        >>> pipeline.pipe(add_one).pipe(double).pipe(to_string)
        >>> asyncio.run(pipeline.execute(5))
        '12'
    """
    
    def __init__(self):
        """Initialize empty pipeline."""
        # Your solution here
        pass
    
    def pipe(self, func: Callable) -> "AsyncPipeline":
        """Add a function to the pipeline."""
        # Your solution here
        pass
    
    async def execute(self, initial_value: Any) -> Any:
        """Execute the pipeline with an initial value."""
        # Your solution here
        pass


# =============================================================================
# TEST RUNNER
# =============================================================================
async def run_async_tests():
    """Run all async tests."""
    print("Running async tests...\n")
    
    # Test 1: Basic async
    print("Test 1: delayed_greeting")
    try:
        result = await delayed_greeting("World", 0.1)
        assert result == "Hello, World!", f"Got: {result}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 2: Concurrent execution
    print("Test 2: fetch_all_users")
    try:
        import time
        start = time.time()
        users = await fetch_all_users([1, 2, 3, 4])
        duration = time.time() - start
        assert len(users) == 4, f"Expected 4 users, got {len(users)}"
        assert duration < 1.0, f"Should be concurrent, took {duration:.1f}s"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 3: Measure execution time
    print("Test 3: measure_execution_time")
    try:
        async def task(): await asyncio.sleep(0.1); return 1
        
        result = await measure_execution_time([task, task, task], concurrent=True)
        assert result["duration"] < 0.3, "Should be concurrent"
        assert len(result["results"]) == 3
        
        result = await measure_execution_time([task, task], concurrent=False)
        assert result["duration"] >= 0.2, "Should be sequential"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 4: Timeout
    print("Test 4: fetch_with_timeout")
    try:
        async def slow(): await asyncio.sleep(5); return "done"
        async def fast(): await asyncio.sleep(0.1); return "done"
        
        result = await fetch_with_timeout(slow, 0.2, "timeout")
        assert result == "timeout", f"Expected timeout, got {result}"
        
        result = await fetch_with_timeout(fast, 1.0, "timeout")
        assert result == "done", f"Expected done, got {result}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 5: Rate limited fetcher
    print("Test 5: RateLimitedFetcher")
    try:
        fetcher = RateLimitedFetcher(max_concurrent=2)
        results = await fetcher.fetch_all(["url1", "url2", "url3"])
        assert len(results) == 3, f"Expected 3 results"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 6: Retry mechanism
    print("Test 6: retry_async")
    try:
        attempts = [0]
        async def flaky():
            attempts[0] += 1
            if attempts[0] < 3:
                raise ValueError("Fail")
            return "success"
        
        result = await retry_async(flaky, max_retries=5, delay=0.1)
        assert result == "success"
        assert attempts[0] == 3
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 7: Event emitter
    print("Test 7: AsyncEventEmitter")
    try:
        emitter = AsyncEventEmitter()
        results = []
        async def handler(data): results.append(data)
        
        emitter.on("test", handler)
        await emitter.emit("test", "hello")
        assert results == ["hello"], f"Got: {results}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 8: Async cache
    print("Test 8: AsyncCache")
    try:
        cache = AsyncCache()
        await cache.set("key1", "value1", ttl=60)
        result = await cache.get("key1")
        assert result == "value1", f"Got: {result}"
        
        result = await cache.get("missing")
        assert result is None
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 9: Queue processor
    print("Test 9: AsyncQueueProcessor")
    try:
        processor = AsyncQueueProcessor(num_workers=2)
        processed = []
        async def handler(item):
            await asyncio.sleep(0.1)
            processed.append(item)
        
        await processor.start(handler)
        await processor.enqueue(1)
        await processor.enqueue(2)
        await asyncio.sleep(0.3)
        await processor.stop()
        assert len(processed) == 2, f"Processed: {processed}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 10: Database pool context manager
    print("Test 10: AsyncDatabasePool")
    try:
        async with AsyncDatabasePool(max_connections=5) as pool:
            result = await pool.execute("SELECT 1")
            assert "query" in result
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 11: Parallel map
    print("Test 11: parallel_map")
    try:
        async def double(x): await asyncio.sleep(0.1); return x * 2
        results = await parallel_map(double, [1, 2, 3], max_concurrent=2)
        assert results == [2, 4, 6], f"Got: {results}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 12: Paginated fetch
    print("Test 12: paginated_fetch")
    try:
        pages = []
        async for page in paginated_fetch(25, page_size=10):
            pages.append(len(page))
        assert pages == [10, 10, 5], f"Got: {pages}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 13: Race
    print("Test 13: race")
    try:
        async def fast(): await asyncio.sleep(0.1); return "fast"
        async def slow(): await asyncio.sleep(1); return "slow"
        result = await race([slow, fast])
        assert result == "fast", f"Got: {result}"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 14: Debouncer
    print("Test 14: AsyncDebouncer")
    try:
        debouncer = AsyncDebouncer(delay=0.2)
        count = [0]
        async def increment(): count[0] += 1; return count[0]
        
        # Rapid calls
        for _ in range(5):
            asyncio.create_task(debouncer.call(increment))
            await asyncio.sleep(0.05)
        
        await asyncio.sleep(0.3)
        # Should only have executed once
        assert count[0] <= 2, f"Called {count[0]} times"
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 15: Pipeline
    print("Test 15: AsyncPipeline")
    try:
        pipeline = AsyncPipeline()
        async def add_one(x): return x + 1
        async def double(x): return x * 2
        
        pipeline.pipe(add_one).pipe(double)
        result = await pipeline.execute(5)
        assert result == 12, f"Got: {result}"  # (5 + 1) * 2 = 12
        print("  ✓ Passed")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    print("\n" + "=" * 50)
    print("Tests complete! Implement the functions and run again.")


def run_tests():
    """Entry point for running tests."""
    asyncio.run(run_async_tests())


if __name__ == "__main__":
    run_tests()
