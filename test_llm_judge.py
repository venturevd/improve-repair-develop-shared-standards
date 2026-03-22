#!/usr/bin/env python3
"""
Test script for the LLM judge functionality.

This script tests:
1. Creating an LLMJudge instance
2. Evaluating prompts with the judge
3. Verifying the evaluation results
"""

import unittest
from agentool.llm_judge import LLMJudge, JudgeDecision


class TestLLMJudge(unittest.TestCase):
    def test_llm_judge_creation(self):
        """Test that an LLMJudge can be created successfully."""
        judge = LLMJudge(model_name="test-model", temperature=0.5, max_tokens=100)
        self.assertIsNotNone(judge.id)
        self.assertEqual(judge.model_name, "test-model")
        self.assertEqual(judge.temperature, 0.5)
        self.assertEqual(judge.max_tokens, 100)

    def test_evaluation(self):
        """Test the evaluation process."""
        judge = LLMJudge(model_name="test-model")

        # Test sentiment evaluation
        result = judge.evaluate(
            prompt="Analyze the sentiment of: 'I love using agent tools!'",
            task="sentiment_analysis"
        )
        self.assertIn("decision", result)
        self.assertIn("explanation", result)
        self.assertEqual(result["model"], "test-model")
        self.assertEqual(result["task"], "sentiment_analysis")

        # Test property evaluation
        result = judge.evaluate(
            prompt="Does this output contain a proper sentiment analysis?",
            task="property_evaluation"
        )
        self.assertIn("decision", result)
        self.assertIn("explanation", result)
        self.assertEqual(result["model"], "test-model")
        self.assertEqual(result["task"], "property_evaluation")

    def test_decision_types(self):
        """Test that all decision types are available."""
        self.assertEqual(JudgeDecision.YES.value, "yes")
        self.assertEqual(JudgeDecision.NO.value, "no")
        self.assertEqual(JudgeDecision.MAYBE.value, "maybe")
        self.assertEqual(JudgeDecision.ERROR.value, "error")


if __name__ == "__main__":
    unittest.main()