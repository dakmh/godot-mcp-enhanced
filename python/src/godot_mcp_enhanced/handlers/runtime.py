"""
Runtime operations tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for runtime tools
ENDPOINT_MAP = {
    "simulate_key_press": "/api/runtime/simulate_key",
    "simulate_action": "/api/runtime/simulate_action",
    "get_runtime_stats": "/api/runtime/get_runtime_stats",
    "get_node_properties": "/api/runtime/get_node_properties",
    "call_node_method": "/api/runtime/call_node_method",
    "get_installed_plugins": "/api/runtime/get_installed_plugins",
    "get_plugin_info": "/api/runtime/get_plugin_info",
    "get_assets_by_type": "/api/runtime/get_assets_by_type",
    "get_asset_info": "/api/runtime/get_asset_info",
    "run_test_script": "/api/runtime/run_test_script",
    "get_input_actions": "/api/runtime/get_input_actions",
}


async def handle_runtime_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle runtime operations tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
