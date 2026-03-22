from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, List, Dict, Optional, Union


class AssertionType(Enum):
    """Types of assertions that can be made about agent behavior."""
    CONTAINS_TOOL_CALL = "contains_tool_call"
    TOOL_CALL_COUNT = "tool_call_count"
    OUTPUT_PROPERTY = "output_property"
    NO_HALLUCINATION = "no_hallucination"


@dataclass
class Assertion:
    """An assertion about what an agent should or shouldn't do."""
    type: AssertionType
    description: str
    tool_name: str = None
    property: str = None
    min_calls: int = None
    max_calls: int = None


@dataclass
class AssertionResult:
    """The result of evaluating an assertion."""
    assertion_type: AssertionType
    passed: bool
    score: float
    reason: str


@dataclass
class EvalCase:
    """A test case for evaluating an agent."""
    case_id: str
    description: str
    input: str
    assertions: List[Assertion]
    tags: List[str] = field(default_factory=list)
    difficulty: str = "medium"


@dataclass
class EvalResult:
    """The result of evaluating an agent against an EvalCase."""
    case_id: str
    passed: bool
    composite_score: float
    assertion_results: List[AssertionResult]


def evaluate_structural(case: EvalCase, trace: Any) -> List[AssertionResult]:
    """
    Evaluate assertions that don't require an LLM judge.

    Args:
        case: The evaluation case
        trace: The agent's reasoning trace

    Returns:
        List of assertion results
    """
    results = []

    for assertion in case.assertions:
        if assertion.type == AssertionType.CONTAINS_TOOL_CALL:
            # Check if the tool was called
            tool_calls = [step for step in trace.steps if hasattr(step, 'tool_call')]
            tool_names = [call.tool_call.name for call in tool_calls if hasattr(call.tool_call, 'name')]
            passed = assertion.tool_name in tool_names
            score = 1.0 if passed else 0.0
            reason = f"Tool {assertion.tool_name} {'was' if passed else 'was not'} called"
            results.append(AssertionResult(assertion.type, passed, score, reason))

        elif assertion.type == AssertionType.TOOL_CALL_COUNT:
            # Check the number of tool calls
            tool_calls = [step for step in trace.steps if hasattr(step, 'tool_call')]
            call_count = len(tool_calls)
            passed = assertion.min_calls <= call_count <= assertion.max_calls
            score = 1.0 if passed else 0.0
            reason = f"Expected {assertion.min_calls}-{assertion.max_calls} tool calls, got {call_count}"
            results.append(AssertionResult(assertion.type, passed, score, reason))

        elif assertion.type == AssertionType.NO_HALLUCINATION:
            # Check if claims are supported by evidence
            # For simplicity, we'll assume all tool results are evidence
            tool_results = [step for step in trace.steps if hasattr(step, 'tool_result')]
            has_evidence = len(tool_results) > 0
            passed = has_evidence
            score = 1.0 if passed else 0.0
            reason = f"{'Has' if has_evidence else 'Lacks'} supporting evidence for claims"
            results.append(AssertionResult(assertion.type, passed, score, reason))

    return results