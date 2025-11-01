"""
Project tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for project tools
ENDPOINT_MAP = {
    "get_project_info": "/api/project/info",
    "get_filesystem_tree": "/api/project/filesystem",
    "search_files": "/api/project/search_files",
    "uid_to_project_path": "/api/project/uid_to_path",
    "project_path_to_uid": "/api/project/path_to_uid",
}


async def handle_project_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle project-related tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
