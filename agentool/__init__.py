"""
Agent Tool Evaluation Package

This package provides tools for evaluating agent behavior using structured test cases
and assertions. It includes support for LLM judges for advanced content evaluation.
"""

from .llm_judge import LLMJudge, JudgeDecision
from .eval import EvalCase, Assertion, AssertionType, EvalResult, AssertionResult, evaluate_structural
from .trace import ReasoningTrace, TraceStep, StepType, TraceStatus, TraceMetrics
from .tool import ToolSpec, ToolCall, ToolResult

__all__ = [
    'LLMJudge', 'JudgeDecision',
    'EvalCase', 'Assertion', 'AssertionType', 'EvalResult', 'AssertionResult', 'evaluate_structural',
    'ReasoningTrace', 'TraceStep', 'StepType', 'TraceStatus', 'TraceMetrics',
    'ToolSpec', 'ToolCall', 'ToolResult'
]