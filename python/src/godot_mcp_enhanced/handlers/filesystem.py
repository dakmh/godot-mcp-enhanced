"""
Direct file system tools handlers (work without Godot running)
"""

from typing import Any
import os
import json
import subprocess
from mcp.types import TextContent, ImageContent


def _normalize_path(path: str) -> str:
    """Convert res:// paths to relative paths"""
    if path.startswith("res://"):
        return path.replace("res://", "./")
    return path


async def handle_read_scene_file(arguments: Any) -> list[TextContent | ImageContent]:
    """Read and parse a .tscn scene file directly from the file system"""
    scene_path = _normalize_path(arguments.get("scene_path", ""))

    try:
        with open(scene_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": scene_path,
                "content": content
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to read scene file: {str(e)}"
            }, indent=2)
        )]


async def handle_write_scene_file(arguments: Any) -> list[TextContent | ImageContent]:
    """Write a .tscn scene file directly to the file system"""
    scene_path = _normalize_path(arguments.get("scene_path", ""))
    content = arguments.get("content", "")

    try:
        os.makedirs(os.path.dirname(scene_path) if os.path.dirname(scene_path) else ".", exist_ok=True)
        with open(scene_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": scene_path,
                "message": "Scene file written successfully"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to write scene file: {str(e)}"
            }, indent=2)
        )]


async def handle_read_script_file(arguments: Any) -> list[TextContent | ImageContent]:
    """Read a .gd script file directly from the file system"""
    script_path = _normalize_path(arguments.get("script_path", ""))

    try:
        with open(script_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": script_path,
                "content": content
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to read script file: {str(e)}"
            }, indent=2)
        )]


async def handle_write_script_file(arguments: Any) -> list[TextContent | ImageContent]:
    """Write a .gd script file directly to the file system"""
    script_path = _normalize_path(arguments.get("script_path", ""))
    content = arguments.get("content", "")

    try:
        os.makedirs(os.path.dirname(script_path) if os.path.dirname(script_path) else ".", exist_ok=True)
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": script_path,
                "message": "Script file written successfully"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to write script file: {str(e)}"
            }, indent=2)
        )]


async def handle_read_project_settings(arguments: Any) -> list[TextContent | ImageContent]:
    """Read project.godot settings file"""
    project_path = arguments.get("project_path", ".")
    settings_file = os.path.join(project_path, "project.godot")

    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            content = f.read()
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": settings_file,
                "content": content
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to read project settings: {str(e)}"
            }, indent=2)
        )]


async def handle_update_project_settings(arguments: Any) -> list[TextContent | ImageContent]:
    """Update specific settings in project.godot file"""
    project_path = arguments.get("project_path", ".")
    settings = arguments.get("settings", {})
    settings_file = os.path.join(project_path, "project.godot")

    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        for key, value in settings.items():
            found = False
            for i, line in enumerate(lines):
                if line.startswith(key):
                    lines[i] = f'{key}="{value}"\n'
                    found = True
                    break
            if not found:
                lines.append(f'{key}="{value}"\n')

        with open(settings_file, 'w', encoding='utf-8') as f:
            f.writelines(lines)

        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "message": "Project settings updated successfully"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to update project settings: {str(e)}"
            }, indent=2)
        )]


async def handle_create_directory(arguments: Any) -> list[TextContent | ImageContent]:
    """Create a directory in the project"""
    dir_path = _normalize_path(arguments.get("dir_path", ""))

    try:
        os.makedirs(dir_path, exist_ok=True)
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": dir_path,
                "message": "Directory created successfully"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to create directory: {str(e)}"
            }, indent=2)
        )]


async def handle_list_directory(arguments: Any) -> list[TextContent | ImageContent]:
    """List contents of a directory"""
    dir_path = _normalize_path(arguments.get("dir_path", "."))
    recursive = arguments.get("recursive", False)

    try:
        if recursive:
            files = []
            for root, dirs, filenames in os.walk(dir_path):
                for filename in filenames:
                    files.append(os.path.join(root, filename))
        else:
            files = [os.path.join(dir_path, f) for f in os.listdir(dir_path)]

        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "path": dir_path,
                "files": files,
                "count": len(files)
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to list directory: {str(e)}"
            }, indent=2)
        )]


async def handle_get_godot_version(arguments: Any) -> list[TextContent | ImageContent]:
    """Get the version of Godot that is configured or running"""
    godot_exe = os.getenv("GODOT_EXECUTABLE")
    if not godot_exe:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": "GODOT_EXECUTABLE environment variable not set"
            }, indent=2)
        )]

    try:
        result = subprocess.run([godot_exe, "--version"],
                              capture_output=True,
                              text=True,
                              timeout=5)
        version = result.stdout.strip()
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "version": version,
                "executable": godot_exe
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": f"Failed to get Godot version: {str(e)}"
            }, indent=2)
        )]


# Map tool names to handler functions
FILESYSTEM_HANDLERS = {
    "read_scene_file": handle_read_scene_file,
    "write_scene_file": handle_write_scene_file,
    "read_script_file": handle_read_script_file,
    "write_script_file": handle_write_script_file,
    "read_project_settings": handle_read_project_settings,
    "update_project_settings": handle_update_project_settings,
    "create_directory": handle_create_directory,
    "list_directory": handle_list_directory,
    "get_godot_version": handle_get_godot_version,
}


async def handle_filesystem_tool(name: str, arguments: Any) -> list[TextContent | ImageContent]:
    """Handle file system tools"""
    handler = FILESYSTEM_HANDLERS.get(name)
    if handler:
        return await handler(arguments)

    return [TextContent(
        type="text",
        text=json.dumps({"success": False, "error": f"Unknown filesystem tool: {name}"}, indent=2)
    )]
