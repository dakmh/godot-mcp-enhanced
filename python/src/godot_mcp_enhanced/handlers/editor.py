"""
Editor tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for editor tools
ENDPOINT_MAP = {
    "get_godot_errors": "/api/editor/errors",
    "get_editor_screenshot": "/api/editor/screenshot",
    "get_running_scene_screenshot": "/api/editor/running_scene_screenshot",
    "execute_editor_script": "/api/editor/execute_script",
    "clear_output_logs": "/api/editor/clear_logs",
}


async def handle_editor_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle editor-related tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    # Handle screenshot results (return as image)
    if name in ["get_editor_screenshot", "get_running_scene_screenshot"]:
        if result.get("success") and "data" in result:
            screenshot_base64 = result["data"].get("screenshot", "")
            if screenshot_base64:
                return [
                    TextContent(type="text", text=f"Screenshot captured successfully"),
                    ImageContent(
                        type="image",
                        data=screenshot_base64,
                        mimeType="image/png"
                    )
                ]

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
