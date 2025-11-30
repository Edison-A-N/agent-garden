"""Main entry point for MCP Code Agent."""

from src.mcp_code_agent.agent.graph import create_agent_graph


def main():
    """Main entry point."""
    # TODO: Implement main CLI interface
    graph = create_agent_graph()
    print("MCP Code Agent initialized")
    print("Graph created:", graph is not None)


if __name__ == "__main__":
    main()
