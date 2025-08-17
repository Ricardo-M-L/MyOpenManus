"""用于管理多个工具的集合类。"""
from typing import Any, Dict, List

from app.exceptions import ToolError
from app.logger import logger
from app.tool.base import BaseTool, ToolFailure, ToolResult


class ToolCollection:
    """已定义工具的集合类。"""

    class Config:
        arbitrary_types_allowed = True

    def __init__(self, *tools: BaseTool):
        """初始化工具集合。
        
        Args:
            *tools: 要添加到集合中的工具
        """
        self.tools = tools
        self.tool_map = {tool.name: tool for tool in tools}

    def __iter__(self):
        """返回工具的迭代器。"""
        return iter(self.tools)

    def to_params(self) -> List[Dict[str, Any]]:
        """将所有工具转换为参数格式。
        
        Returns:
            工具参数列表
        """
        return [tool.to_param() for tool in self.tools]

    async def execute(
        self, *, name: str, tool_input: Dict[str, Any] = None
    ) -> ToolResult:
        """执行指定名称的工具。
        
        Args:
            name: 工具名称
            tool_input: 工具输入参数
            
        Returns:
            工具执行结果
        """
        tool = self.tool_map.get(name)
        if not tool:
            return ToolFailure(error=f"工具 {name} 无效")
        try:
            result = await tool(**tool_input)
            return result
        except ToolError as e:
            return ToolFailure(error=e.message)

    async def execute_all(self) -> List[ToolResult]:
        """按顺序执行集合中的所有工具。
        
        Returns:
            所有工具的执行结果列表
        """
        results = []
        for tool in self.tools:
            try:
                result = await tool()
                results.append(result)
            except ToolError as e:
                results.append(ToolFailure(error=e.message))
        return results

    def get_tool(self, name: str) -> BaseTool:
        """根据名称获取工具。
        
        Args:
            name: 工具名称
            
        Returns:
            工具实例，如果不存在则返回None
        """
        return self.tool_map.get(name)

    def add_tool(self, tool: BaseTool):
        """向集合中添加单个工具。

        如果已存在同名工具，将跳过并记录警告。
        
        Args:
            tool: 要添加的工具
            
        Returns:
            self，支持链式调用
        """
        if tool.name in self.tool_map:
            logger.warning(f"工具 {tool.name} 已存在于集合中，跳过")
            return self

        self.tools += (tool,)
        self.tool_map[tool.name] = tool
        return self

    def add_tools(self, *tools: BaseTool):
        """向集合中添加多个工具。

        如果任何工具与现有工具名称冲突，将跳过并记录警告。
        
        Args:
            *tools: 要添加的工具
            
        Returns:
            self，支持链式调用
        """
        for tool in tools:
            self.add_tool(tool)
        return self
