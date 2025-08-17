# 智能体模块初始化文件
# 导出所有主要的智能体类供其他模块使用

from app.agent.base import BaseAgent
from app.agent.browser import BrowserAgent
from app.agent.mcp import MCPAgent
from app.agent.react import ReActAgent
from app.agent.swe import SWEAgent
from app.agent.toolcall import ToolCallAgent


__all__ = [
    "BaseAgent",         # 智能体基类
    "BrowserAgent",      # 浏览器智能体
    "ReActAgent",        # ReAct智能体
    "SWEAgent",          # 软件工程智能体
    "ToolCallAgent",     # 工具调用智能体
    "MCPAgent",          # MCP智能体
]
