#!/usr/bin/env python3
"""
Demonstration of the agent tool evaluation functionality.

This script shows how to:
1. Create an EvalCase with assertions
2. Generate a ReasoningTrace from an agent execution
3. Evaluate the trace against the case
4. Interpret the results
"""

from agentool import EvalCase, Assertion, AssertionType
from agentool.eval import evaluate_structural
from agentool import ReasoningTrace, TraceStatus
from agentool.tool import ToolCall, ToolResult


def main():
    """Demonstrate the evaluation process."""
    print("Creating evaluation case...")
    case = EvalCase(
        case_id="search_and_summarize_001",
        description="Agent should search and cite specific tool names",
        input="What new agent debugging tools came out this year?",
        assertions=[
            Assertion(
                type=AssertionType.CONTAINS_TOOL_CALL,
                tool_name="search_web",
                description="Must search the web",
            ),
            Assertion(
                type=AssertionType.TOOL_CALL_COUNT,
                min_calls=1, max_calls=3,
                description="Shouldn't over-call tools",
            ),
            Assertion(
                type=AssertionType.OUTPUT_PROPERTY,
                property="mentions at least 2 specific tool names",
                description="Should cite concrete tools, not just categories",
            ),
        ],
        tags=["retrieval", "synthesis"],
    )
    print(f"Created case: {case.case_id}")

    print("\nGenerating example trace...")
    # Create a trace
    trace = ReasoningTrace(
        agent_id="my-research-agent",
        input="What new agent debugging tools came out this year?"
    )

    # Add reasoning steps
    trace.add_reasoning("I need to search for current agent debugging tools.")

    # Add tool call and result
    call = ToolCall(name="search_web", arguments={"query": "agent debugging tools 2026"})
    trace.add_tool_call(call)
    trace.add_tool_result(
        ToolResult(
            call_id=call.id,
            output=["LangSmith", "Braintrust"],
            duration_ms=1240
        )
    )

    # Add more reasoning
    trace.add_reasoning("Found 2 relevant tools. Synthesizing an answer.")

    # Complete the trace
    trace.finish(
        output="The main tools are LangSmith and Braintrust",
        status=TraceStatus.SUCCESS
    )
    print(f"Created trace with {len(trace.steps)} steps")

    print("\nEvaluating trace against case...")
    results = evaluate_structural(case, trace)

    # Calculate overall results
    passed = all(r.passed for r in results)
    composite_score = sum(r.score for r in results) / len(results)

    print("\nEvaluation Results:")
    for result in results:
        print(f"  - {result.assertion_type}: "
              f"Pass: {result.passed}, "
              f"Score: {result.score:.2f}, "
              f"Reason: {result.reason}")

    print("\nDemo completed successfully!")


if __name__ == "__main__":
    main()