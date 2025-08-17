class ToolError(Exception):
    """当工具遇到错误时抛出。"""

    def __init__(self, message):
        self.message = message


class OpenManusError(Exception):
    """所有OpenManus错误的基础异常类"""


class TokenLimitExceeded(OpenManusError):
    """当超过令牌限制时抛出的异常"""
