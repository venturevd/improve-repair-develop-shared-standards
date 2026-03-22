#!/usr/bin/env python3
"""
Verification script for the agent tool evaluation project.

This script verifies that all required files are in place and that the project
is complete.
"""

import os
import sys

# List of required files
required_files = [
    "README.md",
    "evaluation_example.py",
    "evaluation_demo.py",
    "evaluation_with_llm_judges.py",
    "test_evaluation.py",
    "test_llm_judge.py",
    "test_evaluation_with_llm_judges.py",
    "requirements.txt",
    "setup.py",
    "install.sh",
    "verify.sh",
    ".gitignore",
    "MANIFEST.in",
    "agentool/__init__.py",
    "agentool/eval.py",
    "agentool/trace.py",
    "agentool/tool.py",
    "agentool/llm_judge.py",
]

# Check if all required files exist
missing_files = []
for file_path in required_files:
    if not os.path.exists(file_path):
        missing_files.append(file_path)

if missing_files:
    print("ERROR: Missing required files:")
    for file_path in missing_files:
        print(f"  - {file_path}")
    sys.exit(1)

print("All required files are present.")

# Check if the example scripts run without errors
try:
    import subprocess

    print("\nRunning example scripts...")

    # Run evaluation_example.py
    result = subprocess.run(["python3", "evaluation_example.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: evaluation_example.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    # Run evaluation_demo.py
    result = subprocess.run(["python3", "evaluation_demo.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: evaluation_demo.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    # Run evaluation_with_llm_judges.py
    result = subprocess.run(["python3", "evaluation_with_llm_judges.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: evaluation_with_llm_judges.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    print("All example scripts run successfully.")

except Exception as e:
    print(f"ERROR: Failed to run example scripts: {e}")
    sys.exit(1)

# Check if the tests pass
try:
    print("\nRunning tests...")

    # Run test_evaluation.py
    result = subprocess.run(["python3", "test_evaluation.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: test_evaluation.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    # Run test_llm_judge.py
    result = subprocess.run(["python3", "test_llm_judge.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: test_llm_judge.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    # Run test_evaluation_with_llm_judges.py
    result = subprocess.run(["python3", "test_evaluation_with_llm_judges.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: test_evaluation_with_llm_judges.py failed with return code {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        sys.exit(1)

    print("All tests pass successfully.")

except Exception as e:
    print(f"ERROR: Failed to run tests: {e}")
    sys.exit(1)

print("\nProject verification completed successfully!")
print("The project is ready for use.")