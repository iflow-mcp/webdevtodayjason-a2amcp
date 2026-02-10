"""A2AMCP - Agent-to-Agent Model Context Protocol Server"""

from .mcp_server_redis import main, AgentCommunicationServer

__version__ = "0.1.0"
__all__ = ["main", "AgentCommunicationServer"]