#!/usr/bin/env python3
"""
Test script for evaluating agent behavior with LLM judges.

This script tests:
1. Creating an EvalCase with LLM judge assertions
2. Creating a ReasoningTrace with LLM judge calls
3. Evaluating the trace against the case
4. Verifying the results
"""

import unittest
from agentool import EvalCase, Assertion, AssertionType
from agentool.eval import evaluate_structural
from agentool import ReasoningTrace, TraceStatus
from agentool.tool import ToolCall, ToolResult
from agentool.llm_judge import LLMJudge


class TestEvaluationWithLLMJudges(unittest.TestCase):
    def test_eval_case_with_llm_judge(self):
        """Test that an EvalCase with LLM judge assertions can be created successfully."""
        case = EvalCase(
            case_id="llm_judge_test_001",
            description="Agent should use LLM judge for content evaluation",
            input="Analyze the sentiment of this text: 'I love using agent tools!'",
            assertions=[
                Assertion(
                    type=AssertionType.CONTAINS_TOOL_CALL,
                    tool_name="llm_judge",
                    description="Must use LLM judge for analysis",
                ),
                Assertion(
                    type=AssertionType.OUTPUT_PROPERTY,
                    property="contains sentiment analysis",
                    description="Output should include sentiment analysis",
                ),
            ],
            tags=["llm", "judge", "analysis"],
            difficulty="medium",
        )
        self.assertEqual(case.case_id, "llm_judge_test_001")
        self.assertEqual(len(case.assertions), 2)
        self.assertEqual(case.assertions[0].tool_name, "llm_judge")
        self.assertEqual(case.assertions[1].property, "contains sentiment analysis")

    def test_trace_with_llm_judge(self):
        """Test that a ReasoningTrace with LLM judge calls can be created successfully."""
        trace = ReasoningTrace(
            agent_id="sentiment-analysis-agent",
            input="Analyze the sentiment of this text: 'I love using agent tools!'"
        )
        self.assertEqual(trace.agent_id, "sentiment-analysis-agent")
        self.assertEqual(trace.input, "Analyze the sentiment of this text: 'I love using agent tools!'")
        self.assertEqual(len(trace.steps), 0)

        # Add reasoning step
        trace.add_reasoning("I need to analyze the sentiment of the given text.")
        self.assertEqual(len(trace.steps), 1)
        self.assertEqual(trace.steps[0].content, "I need to analyze the sentiment of the given text.")

        # Add LLM judge call and result
        call = ToolCall(
            name="llm_judge",
            arguments={
                "text": "I love using agent tools!",
                "task": "sentiment_analysis"
            }
        )
        trace.add_tool_call(call)
        trace.add_tool_result(
            ToolResult(
                call_id=call.id,
                output={
                    "sentiment": "positive",
                    "confidence": 0.95,
                    "analysis": "The text expresses strong positive sentiment about using agent tools."
                },
                duration_ms=850
            )
        )
        self.assertEqual(len(trace.steps), 3)
        self.assertEqual(trace.steps[1].tool_call.name, "llm_judge")
        self.assertEqual(trace.steps[2].tool_result.output["sentiment"], "positive")

        # Add final reasoning and complete trace
        trace.add_reasoning("The LLM judge determined the sentiment is positive with high confidence.")
        trace.finish(
            output="The sentiment of the text 'I love using agent tools!' is positive. The LLM judge analysis shows high confidence in this assessment.",
            status=TraceStatus.SUCCESS
        )
        self.assertEqual(len(trace.steps), 5)
        self.assertEqual(trace.output, "The sentiment of the text 'I love using agent tools!' is positive. The LLM judge analysis shows high confidence in this assessment.")
        self.assertEqual(trace.status, TraceStatus.SUCCESS)

    def test_evaluation_with_llm_judge(self):
        """Test the evaluation process with LLM judge."""
        # Create a test case
        case = EvalCase(
            case_id="llm_judge_eval_001",
            description="Test evaluation with LLM judge",
            input="Test input",
            assertions=[
                Assertion(
                    type=AssertionType.CONTAINS_TOOL_CALL,
                    tool_name="llm_judge",
                    description="Must call LLM judge",
                ),
                Assertion(
                    type=AssertionType.OUTPUT_PROPERTY,
                    property="contains sentiment analysis",
                    description="Output should contain sentiment analysis",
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
        call = ToolCall(name="llm_judge", arguments={"param": "value"})
        trace.add_tool_call(call)
        trace.add_tool_result(
            ToolResult(
                call_id=call.id,
                output=["positive sentiment"],
                duration_ms=100
            )
        )
        trace.add_reasoning("Final reasoning")
        trace.finish(
            output="The sentiment analysis shows positive sentiment",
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