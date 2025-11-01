"""
Handler registry for MCP tool implementations

This module provides a centralized registry that routes tool calls
to the appropriate handler function based on the tool name.
"""

from typing import Any, Callable, Awaitable
from mcp.types import TextContent, ImageContent

from .project import handle_project_tool, ENDPOINT_MAP as PROJECT_ENDPOINTS
from .scene import handle_scene_tool, ENDPOINT_MAP as SCENE_ENDPOINTS
from .node import handle_node_tool, ENDPOINT_MAP as NODE_ENDPOINTS
from .script import handle_script_tool, ENDPOINT_MAP as SCRIPT_ENDPOINTS
from .editor import handle_editor_tool, ENDPOINT_MAP as EDITOR_ENDPOINTS
from .windsurf import handle_windsurf_tool, ENDPOINT_MAP as WINDSURF_ENDPOINTS
from .runtime import handle_runtime_tool, ENDPOINT_MAP as RUNTIME_ENDPOINTS
from .process import handle_process_tool, PROCESS_HANDLERS
from .filesystem import handle_filesystem_tool, FILESYSTEM_HANDLERS


# Type alias for handler functions
HandlerFunc = Callable[[str, Any], Awaitable[list[TextContent | ImageContent]]]


# Build the complete handler registry
# Maps each tool name to its handler function
_HANDLER_REGISTRY: dict[str, HandlerFunc] = {}

# Project tools
for tool_name in PROJECT_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_project_tool

# Scene tools
for tool_name in SCENE_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_scene_tool

# Node tools
for tool_name in NODE_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_node_tool

# Script tools
for tool_name in SCRIPT_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_script_tool

# Editor tools
for tool_name in EDITOR_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_editor_tool

# Windsurf tools
for tool_name in WINDSURF_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_windsurf_tool

# Runtime tools
for tool_name in RUNTIME_ENDPOINTS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_runtime_tool

# Process management tools
for tool_name in PROCESS_HANDLERS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_process_tool

# File system tools
for tool_name in FILESYSTEM_HANDLERS.keys():
    _HANDLER_REGISTRY[tool_name] = handle_filesystem_tool


def get_handler(tool_name: str) -> HandlerFunc | None:
    """
    Get the handler function for a given tool name

    Args:
        tool_name: Name of the tool to get handler for

    Returns:
        Handler function if found, None otherwise
    """
    return _HANDLER_REGISTRY.get(tool_name)


def get_all_tool_names() -> list[str]:
    """Get a list of all registered tool names"""
    return list(_HANDLER_REGISTRY.keys())


async def call_handler(tool_name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """
    Route a tool call to the appropriate handler

    Args:
        tool_name: Name of the tool to call
        arguments: Arguments to pass to the tool

    Returns:
        List of TextContent or ImageContent responses

    Raises:
        ValueError: If tool name is not registered
    """
    handler = get_handler(tool_name)
    if not handler:
        import json
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Unknown tool: {tool_name}"
            }, indent=2)
        )]

    return await handler(tool_name, arguments)


__all__ = [
    "get_handler",
    "get_all_tool_names",
    "call_handler",
]
