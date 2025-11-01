# Godot MCP Enhanced - Refactoring Plan

## Overview
Refactor the monolithic 1,357-line `mcp_server.py` into a standard Python package structure following best practices for maintainability, testability, and extensibility.

## Current State
- **Single file**: `python/mcp_server.py` (1,357 lines)
- **55 MCP tools** organized into 9 categories
- **Monolithic handler**: 450-line `call_tool()` function
- **Hardcoded config**: Module-level constants
- **No package structure**: Just a standalone module

## Target State
```
python/
├── src/
│   └── godot_mcp_enhanced/
│       ├── __init__.py
│       ├── server.py          # Main entry point & MCP server init
│       ├── config.py          # Configuration management
│       ├── utils.py           # HTTP API abstraction
│       ├── tools.py           # Tool definitions (metadata)
│       └── handlers/          # Handler implementations
│           ├── __init__.py    # Handler registry
│           ├── project.py     # 5 project tools
│           ├── scene.py       # 8 scene tools
│           ├── node.py        # 8 node tools
│           ├── script.py      # 5 script tools
│           ├── editor.py      # 5 editor tools
│           ├── windsurf.py    # 3 windsurf tools
│           ├── process.py     # 2 process management tools
│           ├── filesystem.py  # 9 file system tools
│           └── runtime.py     # 10 runtime tools
├── pyproject.toml             # Updated configuration
├── mcp_server.py.backup       # Original file (backup)
└── test_connection.py         # Existing test script
```

---

## Phase Progress Checklist

### Phase 0: Documentation
- [ ] Create REFACTORING_PLAN.md with complete plan and progress checklist

### Phase 1: Create Package Structure
- [ ] Create `python/src/godot_mcp_enhanced/` directory
- [ ] Add `__init__.py` files for proper package organization
- [ ] Update `pyproject.toml`:
  - [ ] Fix package configuration to use `src/` layout
  - [ ] Add missing metadata (author, URLs, license)
  - [ ] Update entry point to `godot_mcp_enhanced.server:main`

### Phase 2: Extract Configuration
- [ ] Create `src/godot_mcp_enhanced/config.py`:
  - [ ] Define Config class
  - [ ] Extract GODOT_HOST environment variable
  - [ ] Extract GODOT_PORT environment variable
  - [ ] Add godot_base_url property
  - [ ] Add validation and defaults

### Phase 3: Extract Utilities
- [ ] Create `src/godot_mcp_enhanced/utils.py`:
  - [ ] Move `call_godot_api()` function
  - [ ] Update to use Config class
  - [ ] Preserve error handling

### Phase 4: Extract Tool Definitions
- [ ] Create `src/godot_mcp_enhanced/tools.py`:
  - [ ] Move all 55 Tool() definitions
  - [ ] Organize by category:
    - [ ] Project Tools (5 tools)
    - [ ] Scene Tools (8 tools)
    - [ ] Node Tools (8 tools)
    - [ ] Script Tools (5 tools)
    - [ ] Editor Tools (5 tools)
    - [ ] Windsurf Tools (3 tools)
    - [ ] Process Management Tools (2 tools)
    - [ ] File System Tools (9 tools)
    - [ ] Runtime Tools (10 tools)
  - [ ] Create `get_all_tools()` function

### Phase 5: Extract Handler Logic
- [ ] Create `src/godot_mcp_enhanced/handlers/` directory
- [ ] Create `handlers/__init__.py` with handler registry
- [ ] Create handler modules:
  - [ ] `project.py` - Project tools handlers
  - [ ] `scene.py` - Scene tools handlers
  - [ ] `node.py` - Node tools handlers
  - [ ] `script.py` - Script tools handlers
  - [ ] `editor.py` - Editor tools handlers
  - [ ] `windsurf.py` - Windsurf-specific handlers
  - [ ] `process.py` - Process management handlers
  - [ ] `filesystem.py` - File system handlers
  - [ ] `runtime.py` - Runtime operation handlers

### Phase 6: Create Server Entry Point
- [ ] Create `src/godot_mcp_enhanced/server.py`:
  - [ ] Initialize MCP Server instance
  - [ ] Define `list_tools()` decorator function
  - [ ] Define `call_tool()` decorator function
  - [ ] Implement handler registry routing
  - [ ] Define `main()` async entry point
  - [ ] Add `if __name__ == "__main__"` block

### Phase 7: Migration & Testing
- [ ] Verify all imports work correctly
- [ ] Test MCP server startup
- [ ] Run `test_connection.py` to verify functionality
- [ ] Compare behavior with original implementation
- [ ] Move `mcp_server.py` to `mcp_server.py.backup`
- [ ] Update documentation if needed

---

## Tool Categories Reference

### 1. Project Tools (5 tools)
- `get_project_info`
- `get_filesystem_tree`
- `search_files`
- `uid_to_project_path`
- `project_path_to_uid`

### 2. Scene Tools (8 tools)
- `get_scene_tree`
- `get_scene_file_content`
- `create_scene`
- `open_scene`
- `delete_scene`
- `add_scene`
- `play_scene`
- `stop_running_scene`

### 3. Node Tools (8 tools)
- `add_node`
- `delete_node`
- `duplicate_node`
- `move_node`
- `update_property`
- `add_resource`
- `set_anchor_preset`
- `set_anchor_values`

### 4. Script Tools (5 tools)
- `get_open_scripts`
- `view_script`
- `create_script`
- `attach_script`
- `edit_file`

### 5. Editor Tools (5 tools)
- `get_godot_errors`
- `get_editor_screenshot`
- `get_running_scene_screenshot`
- `execute_editor_script`
- `clear_output_logs`

### 6. Windsurf Tools (3 tools)
- `get_windsurf_context`
- `get_live_preview`
- `get_godot_status`

### 7. Process Management Tools (2 tools)
- `check_godot_running`
- `launch_godot`

### 8. File System Tools (9 tools)
- `read_scene_file`
- `write_scene_file`
- `create_directory`
- `delete_file`
- `list_directory`
- `file_exists`
- `read_binary_file`
- `write_binary_file`
- `get_file_info`

### 9. Runtime Tools (10 tools)
- `emit_signal`
- `call_method`
- `inspect_node`
- `get_node_property`
- `set_node_property`
- `monitor_performance`
- `get_singleton_method_list`
- `call_singleton_method`
- `execute_expression`
- `evaluate_gdscript`

---

## Success Criteria
- [ ] All 55 tools work identically to the original implementation
- [ ] `test_connection.py` passes all tests
- [ ] MCP server starts without errors
- [ ] Code is organized into logical modules
- [ ] Each module has a clear, single responsibility
- [ ] Configuration is managed in one place
- [ ] Handler logic is separated by category
- [ ] Package follows standard Python src/ layout
- [ ] Entry point works via `mcp-server` command

---

## Rollback Plan
If issues arise, the original `mcp_server.py.backup` can be restored:
```bash
cd python
mv mcp_server.py.backup mcp_server.py
```

---

## Notes
- We're preserving exact functionality - no behavior changes
- All endpoint mappings remain the same
- Error handling patterns are maintained
- The refactoring is purely structural
- Each phase should be completed and verified before moving to the next
