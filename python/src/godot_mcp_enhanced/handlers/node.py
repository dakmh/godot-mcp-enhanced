"""
Node tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for node tools
ENDPOINT_MAP = {
    "add_node": "/api/node/add",
    "delete_node": "/api/node/delete",
    "duplicate_node": "/api/node/duplicate",
    "move_node": "/api/node/move",
    "update_property": "/api/node/update_property",
    "add_resource": "/api/node/add_resource",
    "set_anchor_preset": "/api/node/set_anchor_preset",
    "set_anchor_values": "/api/node/set_anchor_values",
}


async def handle_node_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle node-related tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
