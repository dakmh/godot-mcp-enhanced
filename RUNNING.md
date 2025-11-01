# Running Godot MCP Enhanced

Quick reference for running the refactored MCP server.

---

## ✅ Prerequisites

Before running, ensure:
- Python 3.10+ installed
- `uv` package manager installed
- Dependencies installed: `cd python && uv sync`
- Godot plugin enabled in your project

---

## 🚀 Running the Server

### **Method 1: Using uv (Recommended)**

```bash
cd c:\MCPServers\dakmh\godot-mcp-enhanced\python
uv run godot-mcp-enhanced
```

This is the **recommended** method as it:
- Uses the project's virtual environment automatically
- Ensures correct dependencies
- Works cross-platform

### **Method 2: Direct Python Module**

```bash
cd c:\MCPServers\dakmh\godot-mcp-enhanced\python
python -m godot_mcp_enhanced.server
```

⚠️ **Note**: Requires activating the virtual environment first:
- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

---

## 🔌 MCP Client Configuration

The server is designed to run via an MCP client (Windsurf, Claude Desktop, Cursor, etc.).

### **Windsurf Configuration**

Create/edit `.windsurf/mcp.json` in your project:

**Windows:**
```json
{
  "mcpServers": {
    "godot-mcp-enhanced": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\path\\to\\godot-mcp-enhanced\\python",
        "run",
        "godot-mcp-enhanced"
      ],
      "env": {
        "GDAI_MCP_SERVER_PORT": "3571",
        "GDAI_RUNTIME_SERVER_PORT": "3572"
      }
    }
  }
}
```

**macOS/Linux:**
```json
{
  "mcpServers": {
    "godot-mcp-enhanced": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/godot-mcp-enhanced/python",
        "run",
        "godot-mcp-enhanced"
      ],
      "env": {
        "GDAI_MCP_SERVER_PORT": "3571",
        "GDAI_RUNTIME_SERVER_PORT": "3572"
      }
    }
  }
}
```

### **Claude Desktop Configuration**

Edit `%APPDATA%\Claude\claude_desktop_config.json` (Windows) or `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS):

```json
{
  "mcpServers": {
    "godot-mcp-enhanced": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/godot-mcp-enhanced/python",
        "run",
        "godot-mcp-enhanced"
      ],
      "env": {
        "GDAI_MCP_SERVER_PORT": "3571"
      }
    }
  }
}
```

---

## 🧪 Testing the Server

### **Test 1: Verify Module Loads**

```bash
cd python
uv run python -c "from godot_mcp_enhanced.server import app; print('✓ Server module loaded successfully')"
```

Expected output: `✓ Server module loaded successfully`

### **Test 2: Count Available Tools**

```bash
cd python
uv run python -c "from godot_mcp_enhanced.tools import get_all_tools; print(f'✓ {len(get_all_tools())} tools available')"
```

Expected output: `✓ 56 tools available`

### **Test 3: Verify Handler Registry**

```bash
cd python
uv run python -c "from godot_mcp_enhanced.handlers import get_all_tool_names; print(f'✓ {len(get_all_tool_names())} handlers registered')"
```

Expected output: `✓ 56 handlers registered`

### **Test 4: Run Server (Manual)**

```bash
cd python
uv run godot-mcp-enhanced
```

Expected behavior:
- Server starts without errors
- Waits for MCP client connection (blocks)
- No output (this is normal - waiting for stdio input)
- Press `Ctrl+C` to stop

---

## 🔧 Environment Variables

Configure these via your MCP client config:

| Variable | Default | Description |
|----------|---------|-------------|
| `GDAI_MCP_SERVER_PORT` | 3571 | Port for Godot HTTP API |
| `GDAI_RUNTIME_SERVER_PORT` | 3572 | Port for runtime operations |
| `GODOT_HOST` | 127.0.0.1 | Godot server host |
| `GODOT_EXECUTABLE` | (none) | Path to Godot executable (for process management) |

---

## 🐛 Troubleshooting

### **"ModuleNotFoundError: No module named 'mcp'"**

Dependencies not installed. Run:
```bash
cd python
uv sync
```

### **"Command 'uv' not found"**

Install uv package manager:
- Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
- macOS/Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`

### **"RuntimeWarning: coroutine 'main' was never awaited"**

Old pyproject.toml entry point. Should be:
```toml
[project.scripts]
godot-mcp-enhanced = "godot_mcp_enhanced.server:main"
```

### **Server Starts But Can't Connect to Godot**

1. Verify Godot plugin is enabled
2. Check "MCP Enhanced" tab in Godot bottom panel
3. Click "Start Server" in Godot
4. Verify port matches (default 3571)

---

## 📝 Usage in MCP Clients

Once configured, use in your MCP client:

**Windsurf:**
```
@godot get_project_info
@godot get_editor_screenshot
@godot get scene tree
```

**Claude Desktop:**
```
Use the godot-mcp-enhanced server to:
- Get project information
- Capture editor screenshot
- Get current scene tree
```

---

## 🔄 Updating Dependencies

After pulling new changes:

```bash
cd python
uv sync
```

This ensures your environment matches the lockfile.

---

## 📚 Additional Documentation

- [Installation Guide](INSTALLATION.md) - Complete setup instructions
- [Main README](README.md) - Feature documentation
- [Refactoring Summary](REFACTORING_SUMMARY.md) - Technical details

---

## ✨ Quick Command Reference

```bash
# Install/update dependencies
cd python && uv sync

# Run server
uv run godot-mcp-enhanced

# Run with Python directly
python -m godot_mcp_enhanced.server

# Test imports
uv run python -c "import godot_mcp_enhanced.server; print('OK')"

# Count tools
uv run python -c "from godot_mcp_enhanced.tools import get_all_tools; print(len(get_all_tools()))"
```

---

<div align="center">

**Ready to build with AI! 🎮🤖**

</div>
