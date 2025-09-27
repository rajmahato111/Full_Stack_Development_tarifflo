#!/usr/bin/env python3
"""Legacy processor with many issues."""

import os
import subprocess
import hashlib

# CRITICAL: Multiple hardcoded secrets
SECRET_KEY = "super-secret-key-123"
DATABASE_URL = "mysql://admin:password123@localhost/db"
API_TOKEN = "abc123def456ghi789"

class LegacyProcessor:
    """Legacy code with accumulated technical debt."""
    
    # CRITICAL: Multiple security vulnerabilities
    def process_user_input(self, user_data, command, file_path):
        """Process user input - MULTIPLE VULNERABILITIES."""
        
        # SQL Injection
        query = f"SELECT * FROM users WHERE name = '{user_data}'"
        
        # Command Injection
        os.system(f"echo {user_data} > {file_path}")
        
        # Path Traversal
        with open(f"/tmp/{file_path}", 'w') as f:
            f.write(user_data)
        
        # Command Execution
        subprocess.run(command, shell=True)
        
        return "processed"
    
    # CRITICAL COMPLEXITY: Extremely nested function
    def mega_complex_function(self, a, b, c, d, e, f, g, h):
        """Extremely complex function with deep nesting."""
        if a > 0:
            if b > 0:
                if c > 0:
                    if d > 0:
                        if e > 0:
                            if f > 0:
                                if g > 0:
                                    if h > 0:
                                        for i in range(a):
                                            for j in range(b):
                                                for k in range(c):
                                                    if i * j * k > 100:
                                                        if i % 2 == 0:
                                                            if j % 3 == 0:
                                                                if k % 5 == 0:
                                                                    return i + j + k
                                                                else:
                                                                    continue
                                                            else:
                                                                continue
                                                        else:
                                                            continue
                                                    else:
                                                        continue
                                    else:
                                        return -1
                                else:
                                    return -2
                            else:
                                return -3
                        else:
                            return -4
                    else:
                        return -5
                else:
                    return -6
            else:
                return -7
        else:
            return -8
    
    # PERFORMANCE: Multiple inefficiencies
    def inefficient_data_processing(self, large_dataset):
        """Process data very inefficiently."""
        results = []
        
        # O(n³) algorithm
        for i in range(len(large_dataset)):
            for j in range(len(large_dataset)):
                for k in range(len(large_dataset)):
                    if i != j and j != k and i != k:
                        # Inefficient string operations
                        temp_string = ""
                        for char in str(large_dataset[i]):
                            temp_string += char
                        
                        # Weak crypto in loop
                        hash_val = hashlib.md5(temp_string.encode()).hexdigest()
                        results.append(hash_val)
        
        return results
    
    # MULTIPLE ISSUES: Security + Performance + Complexity
    def problematic_file_handler(self, file_paths, operations, user_input):
        """Handle files with multiple issues."""
        processed_files = []
        
        for file_path in file_paths:
            # Path traversal vulnerability
            full_path = f"/app/data/{file_path}"
            
            for operation in operations:
                if operation == 'read':
                    # Command injection
                    content = os.popen(f"cat {full_path}").read()
                    
                    # Inefficient processing
                    for i in range(len(content)):
                        for j in range(len(user_input)):
                            if content[i] == user_input[j]:
                                # Memory leak - never cleaned
                                processed_files.append({
                                    'file': file_path,
                                    'content': content,
                                    'match_pos': i,
                                    'user_char': user_input[j]
                                })
                
                elif operation == 'write':
                    # SQL injection in logging
                    log_query = f"INSERT INTO logs VALUES ('{file_path}', '{user_input}')"
                    
                    # Unsafe deserialization
                    import pickle
                    data = pickle.loads(user_input.encode())
        
        return processed_files