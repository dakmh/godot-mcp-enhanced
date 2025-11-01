# Godot MCP Enhanced

<div align="center">

[![Made with Godot](https://img.shields.io/badge/Made%20with-Godot%204.x-478CBF?style=flat&logo=godot%20engine&logoColor=white)](https://godotengine.org)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://badge.mcpx.dev?type=server)](https://modelcontextprotocol.io/introduction)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**A comprehensive Model Context Protocol (MCP) server that enables AI assistants to interact with Godot Engine in real-time**

[Features](#-features) • [Quick Start](#-quick-start) • [Usage Examples](#-usage-examples) • [Documentation](#-documentation)

</div>

---

## 🎯 What is This?

Godot MCP Enhanced bridges AI assistants and the Godot game engine, enabling AI to:

- 🎮 **Build complete games** from natural language descriptions
- 🖼️ **See your editor** through real-time screenshots
- 🔍 **Understand your project** with deep context awareness
- ⚡ **Make live changes** that reflect instantly in Godot
- 🎨 **Use your assets** automatically (sprites, models, sounds)
- 🔌 **Integrate plugins** seamlessly
- 🧪 **Test gameplay** with automated input simulation
- 📊 **Optimize performance** with real-time monitoring

### Why Use This?

Traditional AI coding assistants can write code, but they can't see what your game looks like, understand your scene structure, use your project's assets, or test if the game actually works.

**Godot MCP Enhanced solves all of these problems.**

---

## ✨ Features

### Core Capabilities

- **56 MCP Tools** - Comprehensive API covering all aspects of Godot development
- **Scene & Node Operations** - Create, modify, and manage scenes and nodes
- **Script Management** - Create, edit, and attach GDScript files
- **Asset Discovery** - AI automatically finds and uses your sprites, models, and sounds
- **Live Screenshots** - Capture editor and runtime views for visual feedback
- **Runtime Testing** - Simulate input and test gameplay automatically
- **Performance Monitoring** - Real-time FPS, memory, and draw call stats
- **Plugin Detection** - Auto-detect and use installed Godot plugins
- **Error Reporting** - Capture and debug script and runtime errors

### Supported AI Tools

Works with any MCP-compatible AI client:
- ✅ **Windsurf** - Full MCP support
- ✅ **Claude Desktop** - Native MCP integration
- ✅ **Claude Code CLI** - Command-line MCP
- ✅ **Cursor** - MCP-enabled editor
- ✅ **Kiro IDE** - Godot-focused AI editor
- ✅ **Continue**, **Aider**, **Gemini CLI** - MCP support
- ✅ Any MCP-compatible client

---

## 🚀 Quick Start

### Prerequisites

- **Godot Engine 4.2+** - [Download](https://godotengine.org/download)
- **Python 3.10+** - [Download](https://www.python.org/downloads/)
- **uv** (Python package manager):
  ```bash
  # Windows
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

  # macOS/Linux
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### Installation (5 minutes)

#### 1. Install Godot Plugin

```bash
# Clone or download this repository
git clone https://github.com/dakmh/godot-mcp-enhanced.git

# Copy plugin to your Godot project
cp -r godot-mcp-enhanced/addons/godot_mcp_enhanced your-project/addons/
```

Then in Godot:
1. Open your project
2. **Project → Project Settings → Plugins**
3. Enable **Godot MCP Enhanced**
4. Verify "MCP Enhanced" tab appears in bottom panel showing "Server Running on port 8765"

#### 2. Install Python Server

```bash
cd godot-mcp-enhanced/python
uv sync
```

#### 3. Configure Your MCP Client

Add to your MCP client configuration (`.mcp.json`, `.windsurf/mcp.json`, `claude_desktop_config.json`, etc.):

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
        "GDMCPE_SERVER_PORT": "8765"
      }
    }
  }
}
```

**Important**: Replace `/path/to/godot-mcp-enhanced/python` with your actual path:
- Windows: `"C:\\Users\\YourName\\godot-mcp-enhanced\\python"` (use `\\`)
- macOS/Linux: `"/home/yourname/godot-mcp-enhanced/python"`

**Platform Notes**:
- **Windows**: In `.windsurf\mcp.json` (in your Godot project root)
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json` for Claude Desktop
- **Linux**: `~/.config/Claude/claude_desktop_config.json` for Claude Desktop
- **Windsurf/Cursor**: `.windsurf/mcp.json` or `.cursor/mcp.json` in your project

#### 4. Test It!

Restart your AI client and try:

```
@godot get_project_info
@godot get_editor_screenshot
@godot Create a simple 2D player scene with sprite and collision
```

---

## 💡 Usage Examples

### Example 1: Complete Platformer

```
Create a 2D platformer with:
- Player character that can move and jump
- 3 enemy types with different behaviors
- Collectible coins with particle effects
- Main menu and game over screen
- Background music and sound effects

Use any sprites you find in my project.
```

**AI will**:
- Discover your sprites automatically
- Create all scenes and scripts
- Implement physics and collision
- Add UI with proper anchoring
- Test gameplay with input simulation
- Provide screenshots at each step

### Example 2: Inventory System

```
I have item icons in res://assets/items/
Create an inventory system with:
- Grid-based UI that shows items
- Drag and drop functionality
- Item tooltips
- Save/load system
```

**AI will**:
- Find all your item icons
- Create inventory UI with proper layout
- Implement drag-drop logic
- Add data persistence
- Test the full workflow

### Example 3: Enemy AI

```
I have an enemy sprite at res://sprites/slime.png
Create an enemy that:
- Patrols between two points
- Chases player when nearby
- Has health and takes damage
- Dies with animation
```

**AI will**:
- Use your existing sprite
- Create state machine for AI
- Implement detection and pathfinding
- Add health system
- Test behavior with input simulation

---

## 🔧 Environment Variables

Configure via your MCP client's `env` section:

| Variable | Default | Description |
|----------|---------|-------------|
| `GDMCPE_SERVER_PORT` | `8765` | Port for Godot HTTP API server |
| `GODOT_HOST` | `127.0.0.1` | Godot server host (usually localhost) |
| `GODOT_EXECUTABLE` | _(none)_ | Path to Godot executable (for process management) |

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'mcp'"

Dependencies not installed. Run:
```bash
cd godot-mcp-enhanced/python
uv sync
```

### "Connection refused" or "Can't connect to Godot"

1. Verify Godot plugin is enabled (Project Settings → Plugins)
2. Check "MCP Enhanced" tab in Godot shows "Server Running on port 8765"
3. Verify port in config matches (default: 8765)
4. Restart Godot

### Port Already in Use

Change the port in both places:
1. In Godot plugin config (if available)
2. In your MCP client config: `"GDMCPE_SERVER_PORT": "8775"`

### Windows Path Issues

Use double backslashes in JSON:
```json
"--directory",
"C:\\Users\\YourName\\godot-mcp-enhanced\\python"
```

---

## 📚 Documentation

### For Users
- **[This README](#)** - Complete setup and usage guide
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes

### For Developers
- **[python/README.md](python/README.md)** - Development setup, testing, contributing
- **[docs/REFACTORING.md](docs/REFACTORING.md)** - Architecture and refactoring details

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (see [python/README.md](python/README.md))
5. Commit (`git commit -m 'Add amazing feature'`)
6. Push (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Development Setup

See [python/README.md](python/README.md) for detailed development instructions.

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built on [Model Context Protocol](https://modelcontextprotocol.io/) by Anthropic
- Powered by [Godot Engine](https://godotengine.org/)
- Inspired by the amazing Godot and AI communities

---

## 🔗 Links

- **GitHub**: [github.com/dakmh/godot-mcp-enhanced](https://github.com/dakmh/godot-mcp-enhanced)
- **Issues**: [Report a bug or request a feature](https://github.com/dakmh/godot-mcp-enhanced/issues)
- **Discussions**: [Join the conversation](https://github.com/dakmh/godot-mcp-enhanced/discussions)
- **MCP Docs**: [modelcontextprotocol.io](https://modelcontextprotocol.io/)
- **Godot Docs**: [docs.godotengine.org](https://docs.godotengine.org/)

---

<div align="center">

**Ready to build games with AI! 🎮🤖**

Made with ❤️ for the Godot community

</div>
