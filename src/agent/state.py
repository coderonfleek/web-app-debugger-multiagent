"""Custom state schema for tracking loaded skills."""

from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """State schema for the troubleshooting agent.
    
    Attributes:
        messages: The conversation history, managed by add_messages reducer
        skills_loaded: List of skill names that have been loaded in this session
    """
    messages: Annotated[list, add_messages]
    skills_loaded: list[str]
