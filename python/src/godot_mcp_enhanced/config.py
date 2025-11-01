"""
Configuration management for Godot MCP Enhanced Server
"""

import os


class Config:
    """Configuration for the Godot MCP server"""

    def __init__(self):
        """Initialize configuration from environment variables"""
        self.godot_host: str = os.getenv("GODOT_HOST", "127.0.0.1")
        self.godot_port: int = int(os.getenv("GDAI_MCP_SERVER_PORT", "3571"))

    @property
    def godot_base_url(self) -> str:
        """Get the base URL for Godot HTTP API"""
        return f"http://{self.godot_host}:{self.godot_port}"

    def __repr__(self) -> str:
        return f"Config(host={self.godot_host}, port={self.godot_port})"


# Global configuration instance
config = Config()
