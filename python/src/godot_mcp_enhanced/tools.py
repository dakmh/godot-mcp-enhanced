"""
Tool definitions for Godot MCP Enhanced Server
All 55 MCP tools organized by category
"""

from mcp.types import Tool


def get_all_tools() -> list[Tool]:
    """Get all available MCP tools organized by category"""
    return [
        # ===== PROJECT TOOLS (5) =====
        Tool(
            name="get_project_info",
            description="Get information about the Godot project including name, version, and settings",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_filesystem_tree",
            description="Get a recursive tree view of all files and directories in the project",
            inputSchema={
                "type": "object",
                "properties": {
                    "filters": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "File extensions to filter (e.g., ['.gd', '.tscn'])"
                    }
                }
            }
        ),
        Tool(
            name="search_files",
            description="Search for files in the project using fuzzy matching",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query string"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="uid_to_project_path",
            description="Convert a Godot UID (uid://) to a project path (res://)",
            inputSchema={
                "type": "object",
                "properties": {
                    "uid": {
                        "type": "string",
                        "description": "UID string (e.g., 'uid://abc123')"
                    }
                },
                "required": ["uid"]
            }
        ),
        Tool(
            name="project_path_to_uid",
            description="Convert a project path (res://) to a Godot UID",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Project path (e.g., 'res://scenes/main.tscn')"
                    }
                },
                "required": ["path"]
            }
        ),

        # ===== SCENE TOOLS (8) =====
        Tool(
            name="get_scene_tree",
            description="Get a recursive tree view of all nodes in the current scene with properties",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_scene_file_content",
            description="Get the raw content of the current scene file",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="create_scene",
            description="Create a new scene with a specified root node type",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path where scene will be saved (relative to res://)"
                    },
                    "root_type": {
                        "type": "string",
                        "description": "Type of root node (e.g., 'Node2D', 'Node3D', 'Control')",
                        "default": "Node2D"
                    }
                },
                "required": ["scene_path"]
            }
        ),
        Tool(
            name="open_scene",
            description="Open a scene in the Godot editor",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path to the scene file"
                    }
                },
                "required": ["scene_path"]
            }
        ),
        Tool(
            name="delete_scene",
            description="Delete a scene file from the project",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path to the scene file to delete"
                    }
                },
                "required": ["scene_path"]
            }
        ),
        Tool(
            name="add_scene",
            description="Add a scene as a child node to the current scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path to the scene to add"
                    },
                    "parent_node": {
                        "type": "string",
                        "description": "Path to parent node (leave empty for root)"
                    }
                },
                "required": ["scene_path"]
            }
        ),
        Tool(
            name="play_scene",
            description="Play the current scene or a specific scene in Godot",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Optional: specific scene to play (empty for current)"
                    }
                }
            }
        ),
        Tool(
            name="stop_running_scene",
            description="Stop the currently running scene in Godot",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),

        # ===== NODE TOOLS (8) =====
        Tool(
            name="add_node",
            description="Add a new node to the current scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_type": {
                        "type": "string",
                        "description": "Type of node to add (e.g., 'Sprite2D', 'RigidBody2D')"
                    },
                    "node_name": {
                        "type": "string",
                        "description": "Name for the new node"
                    },
                    "parent_node_path": {
                        "type": "string",
                        "description": "Path to parent node (empty for root)"
                    },
                    "properties": {
                        "type": "object",
                        "description": "Properties to set on the node"
                    }
                },
                "required": ["node_type", "node_name"]
            }
        ),
        Tool(
            name="delete_node",
            description="Delete a node from the current scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node to delete"
                    }
                },
                "required": ["node_path"]
            }
        ),
        Tool(
            name="duplicate_node",
            description="Duplicate an existing node in the scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node to duplicate"
                    }
                },
                "required": ["node_path"]
            }
        ),
        Tool(
            name="move_node",
            description="Move a node to a different parent in the scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node to move"
                    },
                    "new_parent_path": {
                        "type": "string",
                        "description": "Path to the new parent node"
                    }
                },
                "required": ["node_path", "new_parent_path"]
            }
        ),
        Tool(
            name="update_property",
            description="Update a property of a node in the scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node"
                    },
                    "property": {
                        "type": "string",
                        "description": "Property name to update"
                    },
                    "value": {
                        "description": "New value for the property"
                    }
                },
                "required": ["node_path", "property", "value"]
            }
        ),
        Tool(
            name="add_resource",
            description="Add a resource to a node property (e.g., Shape to CollisionShape)",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node"
                    },
                    "resource_type": {
                        "type": "string",
                        "description": "Type of resource (e.g., 'RectangleShape2D')"
                    },
                    "property": {
                        "type": "string",
                        "description": "Property to assign resource to"
                    },
                    "resource_properties": {
                        "type": "object",
                        "description": "Properties to set on the resource"
                    }
                },
                "required": ["node_path", "resource_type", "property"]
            }
        ),
        Tool(
            name="set_anchor_preset",
            description="Set anchor preset for a Control node",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the Control node"
                    },
                    "preset": {
                        "type": "string",
                        "description": "Preset name (e.g., 'center', 'full_rect', 'top_left')"
                    }
                },
                "required": ["node_path", "preset"]
            }
        ),
        Tool(
            name="set_anchor_values",
            description="Set precise anchor values for a Control node",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the Control node"
                    },
                    "anchor_left": {"type": "number"},
                    "anchor_top": {"type": "number"},
                    "anchor_right": {"type": "number"},
                    "anchor_bottom": {"type": "number"}
                },
                "required": ["node_path"]
            }
        ),

        # ===== SCRIPT TOOLS (5) =====
        Tool(
            name="get_open_scripts",
            description="Get a list of all scripts open in the editor with their contents",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="view_script",
            description="View and activate a script in the editor",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_path": {
                        "type": "string",
                        "description": "Path to the script file"
                    }
                },
                "required": ["script_path"]
            }
        ),
        Tool(
            name="create_script",
            description="Create a new GDScript file",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_path": {
                        "type": "string",
                        "description": "Path where script will be saved"
                    },
                    "content": {
                        "type": "string",
                        "description": "Script content"
                    },
                    "base_type": {
                        "type": "string",
                        "description": "Base class (e.g., 'Node', 'CharacterBody2D')",
                        "default": "Node"
                    }
                },
                "required": ["script_path"]
            }
        ),
        Tool(
            name="attach_script",
            description="Attach a script to a node in the scene",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node"
                    },
                    "script_path": {
                        "type": "string",
                        "description": "Path to the script file"
                    }
                },
                "required": ["node_path", "script_path"]
            }
        ),
        Tool(
            name="edit_file",
            description="Edit a file using find and replace",
            inputSchema={
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to the file"
                    },
                    "find": {
                        "type": "string",
                        "description": "Text to find"
                    },
                    "replace": {
                        "type": "string",
                        "description": "Text to replace with"
                    },
                    "regex": {
                        "type": "boolean",
                        "description": "Use regex for find/replace"
                    }
                },
                "required": ["file_path", "find", "replace"]
            }
        ),

        # ===== EDITOR TOOLS (5) =====
        Tool(
            name="get_godot_errors",
            description="Get all errors from Godot including script errors, runtime errors, and logs",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_editor_screenshot",
            description="Capture a screenshot of the Godot editor window (returns base64-encoded PNG)",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_running_scene_screenshot",
            description="Capture a screenshot of the running game window (returns base64-encoded PNG)",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="execute_editor_script",
            description="Execute arbitrary GDScript code in the editor context",
            inputSchema={
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "GDScript code to execute"
                    }
                },
                "required": ["code"]
            }
        ),
        Tool(
            name="clear_output_logs",
            description="Clear the output logs in the Godot editor",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),

        # ===== WINDSURF TOOLS (3) =====
        Tool(
            name="get_windsurf_context",
            description="Get comprehensive context about the current Godot project state for AI understanding",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_live_preview",
            description="Get live preview including screenshot, scene tree, and current script for Windsurf",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_godot_status",
            description="Get current Godot status including version, open scene, and editor state",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),

        # ===== PROCESS MANAGEMENT TOOLS (2) =====
        Tool(
            name="check_godot_running",
            description="Check if Godot editor is currently running and responsive",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="launch_godot",
            description="Launch Godot editor with the current project. Requires GODOT_EXECUTABLE environment variable to be set.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_path": {
                        "type": "string",
                        "description": "Path to the Godot project directory (containing project.godot)"
                    },
                    "editor_mode": {
                        "type": "boolean",
                        "description": "Launch in editor mode (true) or run the project (false)",
                        "default": True
                    }
                },
                "required": ["project_path"]
            }
        ),

        # ===== FILE SYSTEM TOOLS (9) =====
        Tool(
            name="read_scene_file",
            description="Read and parse a .tscn scene file directly from the file system",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path to the scene file (res:// or absolute path)"
                    }
                },
                "required": ["scene_path"]
            }
        ),
        Tool(
            name="write_scene_file",
            description="Write a .tscn scene file directly to the file system",
            inputSchema={
                "type": "object",
                "properties": {
                    "scene_path": {
                        "type": "string",
                        "description": "Path where the scene file will be saved"
                    },
                    "content": {
                        "type": "string",
                        "description": "Complete .tscn file content"
                    }
                },
                "required": ["scene_path", "content"]
            }
        ),
        Tool(
            name="read_script_file",
            description="Read a .gd script file directly from the file system",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_path": {
                        "type": "string",
                        "description": "Path to the script file"
                    }
                },
                "required": ["script_path"]
            }
        ),
        Tool(
            name="write_script_file",
            description="Write a .gd script file directly to the file system",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_path": {
                        "type": "string",
                        "description": "Path where the script file will be saved"
                    },
                    "content": {
                        "type": "string",
                        "description": "Complete script content"
                    }
                },
                "required": ["script_path", "content"]
            }
        ),
        Tool(
            name="read_project_settings",
            description="Read project.godot settings file",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_path": {
                        "type": "string",
                        "description": "Path to the project directory"
                    }
                },
                "required": ["project_path"]
            }
        ),
        Tool(
            name="update_project_settings",
            description="Update specific settings in project.godot file",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_path": {
                        "type": "string",
                        "description": "Path to the project directory"
                    },
                    "settings": {
                        "type": "object",
                        "description": "Settings to update (e.g., {'application/config/name': 'My Game'})"
                    }
                },
                "required": ["project_path", "settings"]
            }
        ),
        Tool(
            name="create_directory",
            description="Create a directory in the project",
            inputSchema={
                "type": "object",
                "properties": {
                    "dir_path": {
                        "type": "string",
                        "description": "Path to the directory to create"
                    }
                },
                "required": ["dir_path"]
            }
        ),
        Tool(
            name="list_directory",
            description="List contents of a directory",
            inputSchema={
                "type": "object",
                "properties": {
                    "dir_path": {
                        "type": "string",
                        "description": "Path to the directory"
                    },
                    "recursive": {
                        "type": "boolean",
                        "description": "List recursively",
                        "default": False
                    }
                },
                "required": ["dir_path"]
            }
        ),
        Tool(
            name="get_godot_version",
            description="Get the version of Godot that is configured or running",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),

        # ===== RUNTIME TOOLS (10) =====
        Tool(
            name="simulate_key_press",
            description="Simulate keyboard key press for testing gameplay",
            inputSchema={
                "type": "object",
                "properties": {
                    "keycode": {
                        "type": "integer",
                        "description": "Key code to simulate (e.g., 32 for Space, 87 for W)"
                    },
                    "pressed": {
                        "type": "boolean",
                        "description": "Whether key is pressed (true) or released (false)",
                        "default": True
                    }
                },
                "required": ["keycode"]
            }
        ),
        Tool(
            name="simulate_action",
            description="Simulate input action (like jump, move_left, etc.) for testing",
            inputSchema={
                "type": "object",
                "properties": {
                    "action_name": {
                        "type": "string",
                        "description": "Name of the input action (e.g., 'ui_accept', 'jump', 'move_left')"
                    },
                    "pressed": {
                        "type": "boolean",
                        "description": "Whether action is pressed or released",
                        "default": True
                    },
                    "strength": {
                        "type": "number",
                        "description": "Action strength (0.0 to 1.0)",
                        "default": 1.0
                    }
                },
                "required": ["action_name"]
            }
        ),
        Tool(
            name="get_runtime_stats",
            description="Get real-time performance statistics (FPS, memory, draw calls, etc.)",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_node_properties",
            description="Get all properties of a node at runtime for debugging",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node (e.g., 'Player', 'Player/Sprite2D')"
                    }
                },
                "required": ["node_path"]
            }
        ),
        Tool(
            name="call_node_method",
            description="Call a method on a node for testing or debugging",
            inputSchema={
                "type": "object",
                "properties": {
                    "node_path": {
                        "type": "string",
                        "description": "Path to the node"
                    },
                    "method_name": {
                        "type": "string",
                        "description": "Name of the method to call"
                    },
                    "args": {
                        "type": "array",
                        "description": "Arguments to pass to the method",
                        "default": []
                    }
                },
                "required": ["node_path", "method_name"]
            }
        ),
        Tool(
            name="get_installed_plugins",
            description="Get list of all installed Godot plugins",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_plugin_info",
            description="Get detailed information about a specific plugin",
            inputSchema={
                "type": "object",
                "properties": {
                    "plugin_name": {
                        "type": "string",
                        "description": "Name of the plugin folder"
                    }
                },
                "required": ["plugin_name"]
            }
        ),
        Tool(
            name="get_assets_by_type",
            description="Get all assets of a specific type (texture, mesh, audio, script, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "asset_type": {
                        "type": "string",
                        "description": "Type of assets to find",
                        "enum": ["texture", "image", "mesh", "model", "3d", "audio", "sound", "script", "scene", "material", "shader"]
                    }
                },
                "required": ["asset_type"]
            }
        ),
        Tool(
            name="get_asset_info",
            description="Get detailed information about a specific asset",
            inputSchema={
                "type": "object",
                "properties": {
                    "asset_path": {
                        "type": "string",
                        "description": "Path to the asset file"
                    }
                },
                "required": ["asset_path"]
            }
        ),
        Tool(
            name="run_test_script",
            description="Execute a test script and return results",
            inputSchema={
                "type": "object",
                "properties": {
                    "script_path": {
                        "type": "string",
                        "description": "Path to the test script file"
                    }
                },
                "required": ["script_path"]
            }
        ),
        Tool(
            name="get_input_actions",
            description="Get all registered input actions and their key bindings",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
    ]
