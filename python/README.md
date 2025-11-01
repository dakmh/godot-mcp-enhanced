# Godot MCP Enhanced - Python Server

Developer documentation for the Python MCP server component.

---

## 📁 Package Structure

```
python/
├── src/godot_mcp_enhanced/
│   ├── __init__.py              # Package initialization
│   ├── server.py                # MCP server entry point
│   ├── config.py                # Configuration management
│   ├── utils.py                 # HTTP API utilities
│   ├── tools.py                 # 56 MCP tool definitions
│   └── handlers/                # Tool handler implementations
│       ├── __init__.py          # Handler registry
│       ├── project.py           # Project tools (5)
│       ├── scene.py             # Scene tools (8)
│       ├── node.py              # Node tools (8)
│       ├── script.py            # Script tools (5)
│       ├── editor.py            # Editor tools (5)
│       ├── windsurf.py          # Windsurf tools (3)
│       ├── process.py           # Process management (2)
│       ├── filesystem.py        # File system tools (9)
│       └── runtime.py           # Runtime tools (11)
├── pyproject.toml               # Package configuration
├── uv.lock                      # Dependency lock file
└── test_connection.py           # Connection testing script
```

---

## 🚀 Development Setup

### Prerequisites

- Python 3.10 or higher
- `uv` package manager ([installation](https://docs.astral.sh/uv/))

### Quick Start

```bash
# Clone and navigate
cd godot-mcp-enhanced/python

# Create virtual environment and install dependencies
uv sync

# Verify installation
uv run python -c "from godot_mcp_enhanced.server import app; print('✓ OK')"
```

---

## 🏃 Running the Server

### For Development

```bash
# Using uv (recommended)
uv run godot-mcp-enhanced

# Or with Python directly (after activating venv)
python -m godot_mcp_enhanced.server
```

### For Testing with MCP Inspector

```bash
# Install MCP inspector (one-time)
npm install -g @modelcontextprotocol/inspector

# Run with inspector
mcp dev godot-mcp-enhanced/python/src/godot_mcp_enhanced/server.py
```

---

## 🧪 Testing

### Quick Tests

```bash
# Test module loads
uv run python -c "import godot_mcp_enhanced.server; print('✓ Server module loaded')"

# Count tools
uv run python -c "from godot_mcp_enhanced.tools import get_all_tools; print(f'✓ {len(get_all_tools())} tools available')"

# Verify handler registry
uv run python -c "from godot_mcp_enhanced.handlers import get_all_tool_names; print(f'✓ {len(get_all_tool_names())} handlers registered')"
```

### Connection Test

```bash
# Test connection to Godot (requires Godot running with plugin enabled)
uv run python test_connection.py
```

Expected output:
```
✓ Project Info: { ... }
✓ Scene Tree: { ... }
✓ All tests passed!
```

### Unit Tests (Future)

```bash
# Run pytest (when tests are added)
uv run pytest
```

---

## 🏗️ Architecture

### Handler Registry Pattern

The server uses a **handler registry** to route tool calls:

1. **Tool Definitions** (`tools.py`) - JSON schemas for each MCP tool
2. **Handlers** (`handlers/*.py`) - Implementation for each category
3. **Registry** (`handlers/__init__.py`) - Maps tool names → handler functions
4. **Server** (`server.py`) - MCP protocol implementation

### Adding a New Tool

1. **Define the tool** in `tools.py`:
   ```python
   Tool(
       name="my_new_tool",
       description="Does something cool",
       inputSchema={
           "type": "object",
           "properties": {
               "param": {"type": "string"}
           },
           "required": ["param"]
       }
   )
   ```

2. **Add handler** in appropriate `handlers/*.py`:
   ```python
   async def handle_my_new_tool(arguments: Any) -> list[TextContent]:
       param = arguments.get("param")
       result = await call_godot_api("/api/my/endpoint", {"param": param})
       return [TextContent(type="text", text=json.dumps(result))]
   ```

3. **Register in handler file**:
   ```python
   ENDPOINT_MAP["my_new_tool"] = "/api/my/endpoint"
   ```

The registry automatically picks it up!

### Configuration

Configuration is managed in `config.py`:

```python
from godot_mcp_enhanced.config import config

# Access configuration
print(config.godot_base_url)  # http://127.0.0.1:8765
print(config.godot_host)      # 127.0.0.1
print(config.godot_port)      # 8765
```

Environment variables:
- `GODOT_HOST` - Godot server host (default: `127.0.0.1`)
- `GDMCPE_SERVER_PORT` - Godot HTTP API port (default: `8765`)

---

## 🔧 Development Commands

```bash
# Install/update dependencies
uv sync

# Run server
uv run godot-mcp-enhanced

# Run with specific Python version
uv run --python 3.11 godot-mcp-enhanced

# Format code (when black is set up)
uv run black src/

# Lint code (when ruff is set up)
uv run ruff check src/

# Type check (when mypy is set up)
uv run mypy src/
```

---

## 📝 Code Style

- **Python 3.10+** features are allowed (match statements, union types)
- **Async/await** for all I/O operations
- **Type hints** on function signatures
- **Docstrings** for public functions
- **JSON** for all MCP responses

### Example Handler

```python
async def handle_example_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """
    Handle example tool

    Args:
        name: Tool name
        arguments: Tool arguments from MCP client

    Returns:
        List of MCP content items (text or image)
    """
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
```

---

## 🐛 Debugging

### Enable Debug Output

```python
# In server.py, add logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Common Issues

**ImportError: No module named 'mcp'**
```bash
# Dependencies not installed
uv sync
```

**Port already in use**
```bash
# Change GDMCPE_SERVER_PORT environment variable
export GDMCPE_SERVER_PORT=8775
```

**Can't connect to Godot**
```bash
# Verify Godot plugin is enabled and running
# Check Godot's "MCP Enhanced" tab shows "Server Running"
```

---

## 🤝 Contributing

### Workflow

1. **Create a branch**: `git checkout -b feature/new-tool`
2. **Make changes**: Edit files in `src/godot_mcp_enhanced/`
3. **Test locally**: Run tests and verify with MCP client
4. **Format code**: `uv run black src/`
5. **Commit**: `git commit -m "Add: new tool for X"`
6. **Push & PR**: Open a pull request

### Testing Checklist

Before submitting a PR:

- [ ] All tools load without errors
- [ ] Handler registry maps all tools correctly
- [ ] Manual testing with MCP client works
- [ ] Code follows style guidelines
- [ ] No type errors (when mypy is set up)

---

## 📚 Resources

- **[MCP Documentation](https://modelcontextprotocol.io/)** - Official MCP spec
- **[Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)** - SDK reference
- **[Main README](../README.md)** - User documentation
- **[Refactoring Details](../docs/REFACTORING.md)** - Architecture decisions

---

## 🔗 Quick Links

- **Run server**: `uv run godot-mcp-enhanced`
- **Test connection**: `uv run python test_connection.py`
- **Verify tools**: `uv run python -c "from godot_mcp_enhanced.tools import get_all_tools; print(len(get_all_tools()))"`

---

<div align="center">

**Happy coding! 🎮🐍**

</div>
