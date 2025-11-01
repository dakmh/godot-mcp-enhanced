"""
Utility functions for Godot MCP Enhanced Server
"""

from typing import Any, Optional
import httpx

from .config import config


async def call_godot_api(endpoint: str, params: Optional[dict] = None) -> dict[str, Any]:
    """
    Call Godot HTTP API endpoint with error handling

    Args:
        endpoint: API endpoint path (e.g., "/api/project/info")
        params: Optional dictionary of parameters to send

    Returns:
        Dictionary containing the API response or error information
    """
    url = f"{config.godot_base_url}{endpoint}"

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, json=params or {})
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        return {
            "success": False,
            "error": f"HTTP error calling Godot API: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Error calling Godot API: {str(e)}"
        }
