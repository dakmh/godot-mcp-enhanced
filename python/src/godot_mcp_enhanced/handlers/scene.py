"""
Scene tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for scene tools
ENDPOINT_MAP = {
    "get_scene_tree": "/api/scene/tree",
    "get_scene_file_content": "/api/scene/file_content",
    "create_scene": "/api/scene/create",
    "open_scene": "/api/scene/open",
    "delete_scene": "/api/scene/delete",
    "add_scene": "/api/scene/add_scene",
    "play_scene": "/api/scene/play",
    "stop_running_scene": "/api/scene/stop",
}


async def handle_scene_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle scene-related tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
