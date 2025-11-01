"""
Godot process management tools handlers
"""

from typing import Any
import os
import json
import subprocess
import httpx
from mcp.types import TextContent, ImageContent

from ..config import config


async def handle_check_godot_running(arguments: Any) -> list[TextContent | ImageContent]:
    """Check if Godot editor is currently running and responsive"""
    try:
        async with httpx.AsyncClient(timeout=2.0) as client:
            response = await client.get(f"{config.godot_base_url}/project_info")
            return [TextContent(
                type="text",
                text=json.dumps({
                    "success": True,
                    "running": True,
                    "responsive": response.status_code == 200
                }, indent=2)
            )]
    except:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "running": False,
                "responsive": False
            }, indent=2)
        )]


async def handle_launch_godot(arguments: Any) -> list[TextContent | ImageContent]:
    """Launch Godot editor with the current project"""
    godot_exe = os.getenv("GODOT_EXECUTABLE")
    if not godot_exe:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": "GODOT_EXECUTABLE environment variable not set. Please set it to your Godot executable path."
            }, indent=2)
        )]

    project_path = arguments.get("project_path")
    editor_mode = arguments.get("editor_mode", True)

    try:
        args = [godot_exe]
        if editor_mode:
            args.extend(["--editor", "--path", project_path])
        else:
            args.extend(["--path", project_path])

        process = subprocess.Popen(args,
                                  stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE,
                                  creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0)

        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "message": f"Godot launched successfully with PID {process.pid}",
                "pid": process.pid,
                "note": "Wait a few seconds for Godot to start and the MCP server to become available"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to launch Godot: {str(e)}"
            }, indent=2)
        )]


# Map tool names to handler functions
PROCESS_HANDLERS = {
    "check_godot_running": handle_check_godot_running,
    "launch_godot": handle_launch_godot,
}


async def handle_process_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle process management tools"""
    handler = PROCESS_HANDLERS.get(name)
    if handler:
        return await handler(arguments)

    return [TextContent(
        type="text",
        text=json.dumps({"success": False, "error": f"Unknown process tool: {name}"}, indent=2)
    )]
