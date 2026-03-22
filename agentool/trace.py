from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, List, Dict, Optional, Union
from datetime import datetime, timezone
import uuid


class StepType(Enum):
    """Types of steps in a reasoning trace."""
    REASONING = "reasoning"
    TOOL_CALL = "tool_call"
    TOOL_RESULT = "tool_result"
    HANDOFF = "handoff"
    MEMORY_READ = "memory_read"
    MEMORY_WRITE = "memory_write"


class TraceStatus(Enum):
    """Status of a reasoning trace."""
    SUCCESS = "success"
    ERROR = "error"
    LOOP_DETECTED = "loop_detected"
    CONTEXT_OVERFLOW = "context_overflow"
    TIMEOUT = "timeout"
    REFUSAL = "refusal"
    IN_PROGRESS = "in_progress"


@dataclass
class TraceStep:
    """One step in a reasoning trace."""
    step_type: StepType
    content: str = None
    tool_call: Any = None
    tool_result: Any = None
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict:
        """Convert the step to a dictionary."""
        step_dict = {
            "step_type": self.step_type.value,
            "timestamp": self.timestamp.isoformat()
        }

        if self.content is not None:
            step_dict["content"] = self.content

        if self.tool_call is not None:
            step_dict["tool_call"] = self.tool_call.to_dict()

        if self.tool_result is not None:
            step_dict["tool_result"] = self.tool_result.to_dict()

        return step_dict


@dataclass
class TraceMetrics:
    """Metrics for a reasoning trace."""
    total_tokens: int = 0
    cost: float = 0.0
    duration_ms: int = 0
    step_count: int = 0
    tool_call_count: int = 0


@dataclass
class ReasoningTrace:
    """A structured record of one agent execution."""
    agent_id: str
    input: str
    steps: List[TraceStep] = field(default_factory=list)
    status: TraceStatus = TraceStatus.IN_PROGRESS
    output: str = None
    metrics: TraceMetrics = field(default_factory=TraceMetrics)
    id: str = field(default_factory=lambda: f"trace_{uuid.uuid4().hex[:8]}")

    def add_reasoning(self, content: str) -> None:
        """Add a reasoning step to the trace."""
        self.steps.append(TraceStep(step_type=StepType.REASONING, content=content))
        self.metrics.step_count += 1

    def add_tool_call(self, tool_call: Any) -> None:
        """Add a tool call step to the trace."""
        self.steps.append(TraceStep(step_type=StepType.TOOL_CALL, tool_call=tool_call))
        self.metrics.step_count += 1
        self.metrics.tool_call_count += 1

    def add_tool_result(self, tool_result: Any) -> None:
        """Add a tool result step to the trace."""
        self.steps.append(TraceStep(step_type=StepType.TOOL_RESULT, tool_result=tool_result))
        self.metrics.step_count += 1

    def finish(self, output: str, status: TraceStatus = TraceStatus.SUCCESS) -> None:
        """Finish the trace with the final output and status."""
        self.output = output
        self.status = status
        self.steps.append(TraceStep(step_type=StepType.REASONING, content=output))
        self.metrics.step_count += 1

    def to_dict(self) -> dict:
        """Convert the trace to a dictionary."""
        return {
            "id": self.id,
            "agent_id": self.agent_id,
            "input": self.input,
            "output": self.output,
            "status": self.status.value,
            "steps": [step.to_dict() for step in self.steps],
            "metrics": {
                "total_tokens": self.metrics.total_tokens,
                "cost": self.metrics.cost,
                "duration_ms": self.metrics.duration_ms,
                "step_count": self.metrics.step_count,
                "tool_call_count": self.metrics.tool_call_count
            }
        }