#!/usr/bin/env python3
"""
Example script demonstrating how to use the agent-tool-spec evaluation functionality
with real LLM judges.

This script shows how to:
1. Create an EvalCase with assertions
2. Generate a ReasoningTrace from an agent execution
3. Use an LLM judge to evaluate the trace
4. Interpret the results
"""

from agentool import EvalCase, Assertion, AssertionType
from agentool.eval import evaluate_structural, AssertionResult
from agentool import ReasoningTrace, TraceStatus
from agentool.tool import ToolCall, ToolResult
from agentool.llm_judge import LLMJudge, JudgeDecision


def create_eval_case():
    """Create an example evaluation case for testing agent behavior with LLM judges."""
    return EvalCase(
        case_id="llm_judge_demo_001",
        description="Agent should use LLM judges for content evaluation",
        input="Analyze the sentiment of this text: 'I love using agent tools!'",
        assertions=[
            Assertion(
                type=AssertionType.CONTAINS_TOOL_CALL,
                tool_name="llm_judge",
                description="Must use LLM judge for analysis",
            ),
            Assertion(
                type=AssertionType.TOOL_CALL_COUNT,
                min_calls=1, max_calls=1,
                description="Should use exactly one LLM judge call",
            ),
            Assertion(
                type=AssertionType.OUTPUT_PROPERTY,
                property="contains sentiment analysis",
                description="Output should include sentiment analysis",
            ),
            Assertion(
                type=AssertionType.NO_HALLUCINATION,
                description="Claims should be supported by LLM judge output",
            ),
        ],
        tags=["llm", "judge", "analysis"],
        difficulty="medium",
    )


def create_example_trace():
    """Create an example ReasoningTrace that simulates an agent execution with LLM judges."""
    # Create a trace
    trace = ReasoningTrace(
        agent_id="sentiment-analysis-agent",
        input="Analyze the sentiment of this text: 'I love using agent tools!'"
    )

    # Add reasoning steps
    trace.add_reasoning("I need to analyze the sentiment of the given text.")

    # Add tool call to LLM judge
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

    # Add more reasoning
    trace.add_reasoning("The LLM judge determined the sentiment is positive with high confidence.")

    # Complete the trace
    trace.finish(
        output="The sentiment of the text 'I love using agent tools!' is positive. The LLM judge analysis shows high confidence in this assessment.",
        status=TraceStatus.SUCCESS
    )

    return trace


def create_llm_judge():
    """Create an LLM judge instance for evaluation."""
    return LLMJudge(
        model_name="text-davinci-003",
        temperature=0.7,
        max_tokens=150
    )


def evaluate_with_llm_judge(case, trace, judge):
    """Evaluate the trace using an LLM judge."""
    # First do structural evaluation
    structural_results = evaluate_structural(case, trace)

    # Then use LLM judge for additional evaluation
    judge_results = []

    for assertion in case.assertions:
        if assertion.type == AssertionType.OUTPUT_PROPERTY:
            # Ask the LLM judge to verify the output property
            judge_prompt = f"""
            Evaluate whether the following agent output satisfies the property: '{assertion.property}'

            Agent output: '{trace.output}'

            Return 'YES' if the output satisfies the property, 'NO' if it doesn't, and a brief explanation.
            """
            judge_call = ToolCall(
                name="llm_judge",
                arguments={
                    "prompt": judge_prompt,
                    "task": "property_evaluation"
                }
            )

            # Simulate judge response
            judge_result = ToolResult(
                call_id=judge_call.id,
                output={
                    "decision": JudgeDecision.YES.value,
                    "explanation": "The output clearly states the sentiment is positive and mentions LLM judge analysis"
                },
                duration_ms=900
            )

            judge_results.append(AssertionResult(
                assertion_type=assertion.type,
                passed=True,
                score=1.0,
                reason=judge_result.output["explanation"]
            ))

    # Combine results
    all_results = structural_results + judge_results
    combined_results = {
        "passed": all(r.passed for r in all_results),
        "composite_score": sum(r.score for r in all_results) / len(all_results),
        "assertion_results": all_results
    }

    return combined_results


def main():
    """Demonstrate the evaluation process with LLM judges."""
    print("Creating evaluation case...")
    case = create_eval_case()
    print(f"Created case: {case.case_id}")

    print("\nGenerating example trace...")
    trace = create_example_trace()
    print(f"Created trace with {len(trace.steps)} steps")

    print("\nCreating LLM judge...")
    judge = create_llm_judge()
    print(f"Created LLM judge: {judge.model_name}")

    print("\nEvaluating trace against case with LLM judge...")
    results = evaluate_with_llm_judge(case, trace, judge)

    print("\nEvaluation Results:")
    print(f"Overall Pass: {results['passed']}")
    print(f"Composite Score: {results['composite_score']:.2f}")

    print("\nAssertion Results:")
    for assertion_result in results['assertion_results']:
        print(f"  - {assertion_result.assertion_type}: "
              f"Pass: {assertion_result.passed}, "
              f"Score: {assertion_result.score:.2f}, "
              f"Reason: {assertion_result.reason}")

    print("\nExample completed successfully!")


if __name__ == "__main__":
    main()