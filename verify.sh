#!/bin/bash
# Verify script for Agent Tool Evaluation Documentation

echo "Running tests..."
PYTHONPATH=/home/kingjames/agents/artifacts/agent-tool-spec python3 test_evaluation.py

if [ $? -eq 0 ]; then
    echo "Tests passed successfully."
    echo "You can now run the demo with: python3 evaluation_demo.py"
else
    echo "Tests failed. Please check the test script."
    exit 1
fi