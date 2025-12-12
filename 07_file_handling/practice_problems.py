"""
File Handling - Practice Problems
==================================

Instructions:
- Solve each problem in the space provided
- Run this file to test your solutions: python practice_problems.py
- Most problems involve creating and manipulating files in this folder
- Clean up temporary files after testing!

Think of these as file operations you'd do in Express for uploads, configs, logs!
"""

import os
import json
import csv
from pathlib import Path
from datetime import datetime

# =============================================================================
# PROBLEM 1: Basic File Operations
# =============================================================================
"""
Create the following:

1. Write a text file "hello.txt" with 3 lines of text
2. Read the file and print its contents
3. Append 2 more lines to the file
4. Read only the first 2 lines of the file
5. Count the total number of lines in the file
6. Count the total number of words in the file

Clean up: Delete the file after you're done.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 2: File Statistics
# =============================================================================
"""
Create a function `get_file_stats(filepath)` that returns a dictionary with:
- filename: name of the file
- extension: file extension
- size_bytes: size in bytes
- size_kb: size in KB (rounded to 2 decimals)
- line_count: number of lines (for text files)
- word_count: number of words (for text files)
- char_count: number of characters
- created_at: file creation time (as ISO string)
- modified_at: file modification time (as ISO string)

Test with a sample file you create.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 3: JSON Data Management
# =============================================================================
"""
Create a "database" using JSON files:

1. Create a function `init_db(filepath)` that creates an empty JSON file with:
   {"users": [], "products": [], "created_at": "..."}

2. Create `add_user(filepath, user_data)` that adds a user with auto-generated ID

3. Create `get_users(filepath)` that returns all users

4. Create `update_user(filepath, user_id, updates)` that updates a user

5. Create `delete_user(filepath, user_id)` that removes a user

Test all CRUD operations and verify the JSON file contents.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 4: CSV Report Generator
# =============================================================================
"""
Create a sales report system:

1. Create sample data:
   sales = [
       {"date": "2024-01-01", "product": "Laptop", "quantity": 5, "unit_price": 999.99},
       {"date": "2024-01-01", "product": "Mouse", "quantity": 20, "unit_price": 29.99},
       {"date": "2024-01-02", "product": "Keyboard", "quantity": 10, "unit_price": 79.99},
       {"date": "2024-01-02", "product": "Monitor", "quantity": 3, "unit_price": 299.99},
       {"date": "2024-01-03", "product": "Laptop", "quantity": 2, "unit_price": 999.99},
   ]

2. Write to CSV file "sales.csv"

3. Create function `generate_report(csv_file)` that:
   - Reads the CSV
   - Calculates total revenue per product
   - Calculates daily totals
   - Returns a summary dictionary

4. Create function `export_report(report, filepath)` that:
   - Exports the report to both JSON and a formatted text file
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 5: Log File Parser
# =============================================================================
"""
Create a log file analyzer:

Sample log format (create this file first):
```
[2024-01-15 10:30:22] INFO: Application started
[2024-01-15 10:30:23] DEBUG: Loading configuration
[2024-01-15 10:31:00] ERROR: Database connection failed
[2024-01-15 10:31:05] INFO: Retrying connection
[2024-01-15 10:31:10] INFO: Connected to database
[2024-01-15 10:32:00] WARNING: High memory usage (85%)
[2024-01-15 10:33:00] ERROR: Out of memory exception
```

Create functions:
1. `parse_log_file(filepath)` - returns list of parsed log entries
2. `filter_by_level(logs, level)` - filter logs by level
3. `filter_by_time_range(logs, start, end)` - filter by timestamp
4. `get_error_summary(logs)` - count errors and list error messages
5. `export_filtered_logs(logs, filepath)` - export to new file
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 6: Configuration File System
# =============================================================================
"""
Create a configuration system that supports multiple environments:

Files to create:
- config/default.json (base settings)
- config/development.json (dev overrides)
- config/production.json (prod overrides)

Create a ConfigLoader class that:
1. Loads the default config
2. Merges environment-specific config on top
3. Supports nested configs (deep merge)
4. Has get(key, default) method with dot notation support
   e.g., config.get("database.host", "localhost")
5. Validates required config keys

Example:
default.json: {"database": {"host": "localhost", "port": 5432}, "debug": true}
production.json: {"database": {"host": "prod-server"}, "debug": false}
Result for production: {"database": {"host": "prod-server", "port": 5432}, "debug": false}
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 7: Batch File Processor
# =============================================================================
"""
Create a batch processor for text files:

1. Create function `process_files(input_dir, output_dir, processor_func)`:
   - Finds all .txt files in input_dir
   - Applies processor_func to each file's content
   - Saves processed content to output_dir with same filename
   - Returns summary (files processed, total bytes, etc.)

2. Create these processor functions:
   - uppercase_processor(content) - converts to uppercase
   - line_number_processor(content) - adds line numbers
   - word_count_processor(content) - adds word count at end

3. Test with sample files and all processors
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 8: Data Backup System
# =============================================================================
"""
Create a backup system:

1. Create function `create_backup(source_dir, backup_dir)`:
   - Creates timestamped backup folder (backup_2024-01-15_103000)
   - Copies all files from source to backup folder
   - Creates manifest.json with file list and checksums
   - Returns backup info

2. Create function `restore_backup(backup_dir, restore_dir)`:
   - Reads manifest
   - Copies files to restore location
   - Verifies checksums match
   - Returns restore status

3. Create function `list_backups(backup_dir)`:
   - Lists all backups with timestamps and sizes

4. Create function `cleanup_old_backups(backup_dir, keep_count)`:
   - Keeps only the N most recent backups

Note: For checksums, you can use hashlib.md5(content).hexdigest()
"""

# YOUR CODE HERE:
import hashlib
import shutil




# =============================================================================
# PROBLEM 9: Template File System
# =============================================================================
"""
Create a simple template engine (like Jinja2 but simpler):

1. Create template files with placeholders: {{variable_name}}
   Example template.txt:
   ```
   Hello, {{name}}!
   Your order #{{order_id}} has been {{status}}.
   Total: ${{amount}}
   ```

2. Create function `render_template(template_path, variables)`:
   - Reads template file
   - Replaces all {{placeholders}} with values from variables dict
   - Returns rendered string

3. Create function `render_to_file(template_path, variables, output_path)`:
   - Renders and saves to file

4. Create function `batch_render(template_path, data_list, output_dir)`:
   - Renders template for each item in data_list
   - Saves with auto-generated filenames

Test with email templates and user data.
"""

# YOUR CODE HERE:




# =============================================================================
# PROBLEM 10: File-Based Cache System
# =============================================================================
"""
Create a file-based caching system (like Redis but using files):

Create class FileCache:
    - __init__(cache_dir, default_ttl=300) - ttl in seconds
    - set(key, value, ttl=None) - stores value with expiry
    - get(key, default=None) - returns value or default if expired/missing
    - delete(key) - removes cached item
    - clear() - removes all cached items
    - cleanup() - removes expired items
    - stats() - returns cache statistics

Storage format (as JSON files or single JSON file):
{
    "key": {
        "value": ...,
        "created_at": "...",
        "expires_at": "..."
    }
}

Test with various data types and expiry scenarios.
"""

# YOUR CODE HERE:




# =============================================================================
# BONUS: File Watcher
# =============================================================================
"""
Create a simple file watcher (like nodemon):

Create class FileWatcher:
    - __init__(watch_dir, callback, patterns=["*.py"])
    - start() - starts watching
    - stop() - stops watching
    - The callback receives (event_type, filepath)
    - Events: "created", "modified", "deleted"

Implementation hint:
- Store file modification times
- Periodically check for changes
- Use threading for background monitoring

Test by watching a folder and modifying files.
"""

# YOUR CODE HERE:
import time
import threading




# =============================================================================
# Helper: Cleanup function
# =============================================================================
def cleanup_test_files():
    """Clean up any test files created during practice."""
    test_files = [
        "hello.txt", "sales.csv", "output.txt", "app.log",
        "data.json", "db.json", "backup_manifest.json"
    ]
    test_dirs = ["config", "backups", "output", "cache", "templates"]
    
    for f in test_files:
        if Path(f).exists():
            Path(f).unlink()
            print(f"Deleted: {f}")
    
    for d in test_dirs:
        if Path(d).exists():
            shutil.rmtree(d)
            print(f"Deleted directory: {d}")

# Uncomment to clean up after testing:
# cleanup_test_files()

# =============================================================================
# Run this file to test your solutions!
# =============================================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Running File Handling Practice Problems")
    print("=" * 50)
    print("\nComplete each problem above and run this file!")
    print("Use: python practice_problems.py")
    print("\nTip: Call cleanup_test_files() to remove test files when done.")
