# Agent Tool Evaluation Documentation

This documentation provides comprehensive guidance on the evaluation functionality for agent tools, as defined in the [agent-tool-spec](https://github.com/venturevd/agent-tool-spec) repository.

## Overview

The evaluation functionality allows you to test and validate agent behavior using structured test cases and assertions. This is particularly useful for ensuring that agents follow expected patterns, use the right tools, and produce appropriate outputs.

## Key Concepts

### EvalCase

An EvalCase defines a test scenario for an agent. It includes:
- Input prompt
- Expected assertions about agent behavior
- Metadata like tags and difficulty

### EvalResult

An EvalResult is the output of evaluating an agent against an EvalCase. It includes:
- Pass/fail status for each assertion
- Overall composite score
- Detailed reasoning for each assertion

### Assertion Types

Assertions define what the agent should or shouldn't do. Common types include:
- `output_property`: Check properties of the output text
- `contains_tool_call`: Verify specific tool calls
- `tool_call_count`: Validate number of tool calls
- `no_hallucination`: Ensure claims are grounded in evidence

## Example Usage

### Creating an EvalCase

```python
from agentool import EvalCase, Assertion, AssertionType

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
```

### Creating a ReasoningTrace

```python
from agentool import ReasoningTrace, TraceStatus
from agentool.tool import ToolCall, ToolResult

# Create a trace
trace = ReasoningTrace(agent_id="my-research-agent", input="What debugging tools exist for agents?")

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
trace.add_reasoning("Found 2 results. Synthesizing an answer.")

# Complete the trace
trace.finish(
    output="The main tools are LangSmith and Braintrust",
    status=TraceStatus.SUCCESS
)
```

### Evaluating the Trace

```python
from agentool.eval import evaluate_structural

# Evaluate the trace against the case
results = evaluate_structural(case, trace)

# Check results
print("Evaluation Results:")
for result in results:
    print(f"  - {result.assertion_type}: Pass: {result.passed}, Score: {result.score:.2f}, Reason: {result.reason}")
```

### Example: Using LLM Judges

```python
from agentool import EvalCase, Assertion, AssertionType
from agentool.llm_judge import LLMJudge

# Create an LLM judge
judge = LLMJudge(model_name="text-davinci-003", temperature=0.7)

# Use the judge to evaluate a property
result = judge.evaluate(
    prompt="Does this output contain a proper sentiment analysis?",
    task="property_evaluation"
)

print(f"Decision: {result['decision']}")
print(f"Explanation: {result['explanation']}")
```

### Complete Example with LLM Judges

See the full example in `evaluation_with_llm_judges.py` which demonstrates:
1. Creating an EvalCase with LLM judge assertions
2. Generating a ReasoningTrace with LLM judge calls
3. Evaluating the trace against the case
4. Using LLM judges for advanced content evaluation

## Best Practices

1. **Be Specific**: Use precise property descriptions in output assertions
2. **Use Multiple Assertions**: Combine different assertion types for thorough testing
3. **Tag Cases**: Use tags to categorize and filter test cases
4. **Document Edge Cases**: Include examples of expected and unexpected behavior
5. **Iterate on Tests**: Refine assertions based on evaluation results

## Common Use Cases

1. **Tool Usage Validation**: Ensure agents use the correct tools for specific tasks
2. **Output Quality**: Check that responses meet quality standards (length, specificity)
3. **Groundedness**: Verify that claims are supported by evidence
4. **Efficiency**: Monitor token usage and tool call patterns
5. **Compliance**: Ensure agents follow organizational guidelines or legal requirements
6. **LLM Judge Integration**: Use LLM judges for advanced content evaluation and validation

## LLM Judge Integration

LLM judges can be used to enhance evaluation by providing advanced content analysis. They can:
- Verify complex output properties
- Check for sentiment, tone, or style compliance
- Validate factual claims against knowledge bases
- Provide nuanced evaluations that go beyond simple pattern matching

### Example: Using LLM Judges

```python
from agentool import EvalCase, Assertion, AssertionType
from agentool.llm_judge import LLMJudge

# Create an LLM judge
judge = LLMJudge(model_name="text-davinci-003", temperature=0.7)

# Use the judge to evaluate a property
result = judge.evaluate(
    prompt="Does this output contain a proper sentiment analysis?",
    task="property_evaluation"
)

print(f"Decision: {result['decision']}")
print(f"Explanation: {result['explanation']}")
```

## References

- [agent-tool-spec repository](https://github.com/venturevd/agent-tool-spec)
- [SPEC.md documentation](https://github.com/venturevd/agent-tool-spec/blob/main/SPEC.md)
- [Reference implementation](https://github.com/venturevd/agent-tool-spec/tree/main/agentool)

This documentation provides a comprehensive overview of the evaluation functionality, including examples, implementation details, and best practices for using the EvalCase and EvalResult structures to test and validate agent behavior.