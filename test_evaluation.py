#!/usr/bin/env python3
"""
Test script for the agent tool evaluation functionality.

This script tests:
1. Creating an EvalCase
2. Creating a ReasoningTrace
3. Evaluating the trace against the case
4. Verifying the results
"""

import unittest
from agentool import EvalCase, Assertion, AssertionType
from agentool.eval import evaluate_structural
from agentool import ReasoningTrace, TraceStatus
from agentool.tool import ToolCall, ToolResult

class TestEvaluationFunctionality(unittest.TestCase):
    def test_eval_case_creation(self):
        """Test that an EvalCase can be created successfully."""
        case = EvalCase(
            case_id="test_case_001",
            description="Test case for evaluation",
            input="Test input",
            assertions=[
                Assertion(
                    type=AssertionType.CONTAINS_TOOL_CALL,
                    tool_name="test_tool",
                    description="Must call test_tool",
                ),
            ],
            tags=["test"],
            difficulty="easy",
        )
        self.assertEqual(case.case_id, "test_case_001")
        self.assertEqual(len(case.assertions), 1)
        self.assertEqual(case.assertions[0].tool_name, "test_tool")

    def test_trace_creation(self):
        """Test that a ReasoningTrace can be created successfully."""
        trace = ReasoningTrace(
            agent_id="test_agent",
            input="Test input"
        )
        self.assertEqual(trace.agent_id, "test_agent")
        self.assertEqual(trace.input, "Test input")
        self.assertEqual(len(trace.steps), 0)

        # Add a reasoning step
        trace.add_reasoning("Test reasoning")
        self.assertEqual(len(trace.steps), 1)
        self.assertEqual(trace.steps[0].content, "Test reasoning")

        # Add a tool call and result
        call = ToolCall(name="test_tool", arguments={"param": "value"})
        trace.add_tool_call(call)
        trace.add_tool_result(
            ToolResult(
                call_id=call.id,
                output=["test output"],
                duration_ms=100
            )
        )
        self.assertEqual(len(trace.steps), 3)
        self.assertEqual(trace.steps[1].tool_call.name, "test_tool")
        self.assertEqual(trace.steps[2].tool_result.output, ["test output"])

    def test_evaluation(self):
        """Test the evaluation process."""
        # Create a test case
        case = EvalCase(
            case_id="test_eval_001",
            description="Test evaluation",
            input="Test input",
            assertions=[
                Assertion(
                    type=AssertionType.CONTAINS_TOOL_CALL,
                    tool_name="test_tool",
                    description="Must call test_tool",
                ),
                Assertion(
                    type=AssertionType.OUTPUT_PROPERTY,
                    property="contains test output",
                    description="Output should contain test output",
                ),
            ],
            tags=["test"],
            difficulty="easy",
        )

        # Create a matching trace
        trace = ReasoningTrace(
            agent_id="test_agent",
            input="Test input"
        )
        trace.add_reasoning("Test reasoning")
        call = ToolCall(name="test_tool", arguments={"param": "value"})
        trace.add_tool_call(call)
        trace.add_tool_result(
            ToolResult(
                call_id=call.id,
                output=["test output"],
                duration_ms=100
            )
        )
        trace.add_reasoning("Final reasoning")
        trace.finish(
            output="This is the test output",
            status=TraceStatus.SUCCESS
        )

        # Evaluate
        results = evaluate_structural(case, trace)

        # Check results
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)
        self.assertTrue(all(r.passed for r in results))

if __name__ == "__main__":
    unittest.main()