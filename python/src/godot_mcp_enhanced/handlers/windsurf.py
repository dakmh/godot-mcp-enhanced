"""
Windsurf-specific tools handlers
"""

from typing import Any
import json
from mcp.types import TextContent, ImageContent

from ..utils import call_godot_api


# Endpoint mappings for Windsurf tools
ENDPOINT_MAP = {
    "get_windsurf_context": "/api/windsurf/context",
    "get_live_preview": "/api/windsurf/live_preview",
    "get_godot_status": "/api/windsurf/status",
}


async def handle_windsurf_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle Windsurf-specific tools by proxying to Godot API"""
    endpoint = ENDPOINT_MAP[name]
    result = await call_godot_api(endpoint, arguments or {})

    # Handle live preview with image
    if name == "get_live_preview":
        if result.get("success") and "data" in result:
            data = result["data"]
            screenshot = data.get("screenshot", "")

            response = [
                TextContent(
                    type="text",
                    text=json.dumps({
                        "scene_tree": data.get("scene_tree"),
                        "current_script": data.get("current_script")
                    }, indent=2)
                )
            ]

            if screenshot:
                response.append(ImageContent(
                    type="image",
                    data=screenshot,
                    mimeType="image/png"
                ))

            return response

    return [TextContent(
        type="text",
        text=json.dumps(result, indent=2)
    )]
