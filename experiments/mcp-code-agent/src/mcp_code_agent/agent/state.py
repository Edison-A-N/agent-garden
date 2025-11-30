"""Agent state definitions for LangGraph."""

from typing import TypedDict, List, Optional, Dict, Any


class AgentState(TypedDict):
    """State for the MCP code agent."""
    
    user_request: str
    mcp_servers: List[str]
    discovered_tools: List[Dict[str, Any]]
    generated_code: Optional[str]
    execution_result: Optional[Dict[str, Any]]
    error: Optional[str]
    iteration_count: int
    workspace_path: str
    code_files: List[str]  # Paths to generated tool code files

