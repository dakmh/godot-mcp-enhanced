"""
Script tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for script tools
ENDPOINT_MAP = {
    "get_open_scripts": "/api/script/get_open_scripts",
    "view_script": "/api/script/view",
    "create_script": "/api/script/create",
    "attach_script": "/api/script/attach",
    "edit_file": "/api/script/edit_file",
}


async def handle_script_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle script-related tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
