# MCP Code Agent

A Python agent that executes code to interact with MCP servers efficiently, reducing token usage and enabling progressive tool discovery.

## Features

- **Code Execution**: Executes generated code in a secure sandbox environment
- **Progressive Tool Discovery**: Loads tools on-demand instead of loading all definitions upfront
- **Context Efficiency**: Filters and transforms data before it reaches the model context
- **State Persistence**: Saves code and intermediate results to filesystem
- **Skills Management**: Reusable code snippets and workflows

## Prerequisites

Before using this agent, you need to generate Python tool packages from MCP server configurations using [mcp2code](https://github.com/Edison-A-N/mcp-garden/tree/main/experiments/mcp2code):

```bash
# Install mcp2code (follow instructions in the mcp2code repository)
# Then generate tool packages from your mcp.json configuration:
# mcp2code generate --config path/to/mcp.json --output _generated
```

This will create a `_generated/` directory containing Python packages for each MCP server. Each package provides async functions corresponding to MCP tools.

## Installation

Using `uv`:

```bash
# Install dependencies from requirements.txt
uv pip install -r requirements.txt

# Or install the package in development mode
uv pip install -e .
```

## Project Structure

```
mcp-code-agent/
├── src/
│   └── mcp_code_agent/
│       ├── agent/             # LangGraph agent orchestration
│       ├── executor/          # Code execution engine
│       └── codegen_adapter/   # Code generation adapter
├── _generated/                # Generated MCP tool packages (from mcp2code)
├── skills/                    # Reusable agent skills
└── requirements.txt
```

## Usage

Coming soon...

## Development

```bash
# Format code
black src/

# Type checking
mypy src/
```

## License

MIT

