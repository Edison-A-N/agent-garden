# Agent Garden 🌱

> Experimental playground for AI agent implementations

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 🎯 Overview

**Agent Garden** is a collection of experimental AI agent projects. Each experiment explores different approaches to building intelligent agents with various tools and frameworks.

## 🧪 Experiments

### [mcp-code-agent](experiments/mcp-code-agent/)

A Python agent that executes code to interact with MCP servers efficiently, reducing token usage and enabling progressive tool discovery.

**Key Features:**
- Executes generated code in a secure sandbox environment
- Progressive tool discovery with on-demand loading
- Context efficiency through data filtering and transformation
- State persistence and skills management

**Prerequisites:**

Before using this agent, you need to generate Python tool packages from MCP server configurations using [mcp2code](https://github.com/Edison-A-N/mcp-garden/tree/main/experiments/mcp2code):

```bash
# Install and use mcp2code to generate tool packages
# This will create _generated/ directory with Python packages for each MCP server
```

The generated tool packages will be placed in the `_generated/` directory, which the agent will use to interact with MCP servers.

See [experiments/mcp-code-agent/README.md](experiments/mcp-code-agent/README.md) for more details.

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.
