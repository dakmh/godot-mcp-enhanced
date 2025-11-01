"""
Godot MCP Enhanced Server
Main entry point and MCP server initialization
"""

import asyncio
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent, ImageContent

from .tools import get_all_tools
from .handlers import call_handler


# Initialize MCP server
app = Server("godot-mcp-enhanced")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List all available MCP tools"""
    return get_all_tools()


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle tool calls by routing to appropriate handlers"""
    return await call_handler(name, arguments)


async def async_main():
    """Async main function for the MCP server"""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


def main():
    """Main entry point for the MCP server (synchronous wrapper)"""
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
