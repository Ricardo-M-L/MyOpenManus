"""本地和沙箱环境的文件操作接口和实现。"""

import asyncio
from pathlib import Path
from typing import Optional, Protocol, Tuple, Union, runtime_checkable

from app.config import SandboxSettings
from app.exceptions import ToolError
from app.sandbox.client import SANDBOX_CLIENT


PathLike = Union[str, Path]


@runtime_checkable
class FileOperator(Protocol):
    """不同环境中文件操作的接口。"""

    async def read_file(self, path: PathLike) -> str:
        """从文件读取内容。"""
        ...

    async def write_file(self, path: PathLike, content: str) -> None:
        """向文件写入内容。"""
        ...

    async def is_directory(self, path: PathLike) -> bool:
        """检查路径是否指向目录。"""
        ...

    async def exists(self, path: PathLike) -> bool:
        """检查路径是否存在。"""
        ...

    async def run_command(
        self, cmd: str, timeout: Optional[float] = 120.0
    ) -> Tuple[int, str, str]:
        """运行shell命令并返回（返回代码，标准输出，标准错误）。"""
        ...


class LocalFileOperator(FileOperator):
    """本地文件系统的文件操作实现。"""

    encoding: str = "utf-8"

    async def read_file(self, path: PathLike) -> str:
        """从本地文件读取内容。"""
        try:
            return Path(path).read_text(encoding=self.encoding)
        except Exception as e:
            raise ToolError(f"读取 {path} 失败: {str(e)}") from None

    async def write_file(self, path: PathLike, content: str) -> None:
        """向本地文件写入内容。"""
        try:
            Path(path).write_text(content, encoding=self.encoding)
        except Exception as e:
            raise ToolError(f"写入 {path} 失败: {str(e)}") from None

    async def is_directory(self, path: PathLike) -> bool:
        """检查路径是否指向目录。"""
        return Path(path).is_dir()

    async def exists(self, path: PathLike) -> bool:
        """检查路径是否存在。"""
        return Path(path).exists()

    async def run_command(
        self, cmd: str, timeout: Optional[float] = 120.0
    ) -> Tuple[int, str, str]:
        """在本地运行shell命令。"""
        process = await asyncio.create_subprocess_shell(
            cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )

        try:
            stdout, stderr = await asyncio.wait_for(
                process.communicate(), timeout=timeout
            )
            return (
                process.returncode or 0,
                stdout.decode(),
                stderr.decode(),
            )
        except asyncio.TimeoutError as exc:
            try:
                process.kill()
            except ProcessLookupError:
                pass
            raise TimeoutError(
                f"命令 '{cmd}' 在 {timeout} 秒后超时"
            ) from exc


class SandboxFileOperator(FileOperator):
    """沙箱环境的文件操作实现。"""

    def __init__(self):
        self.sandbox_client = SANDBOX_CLIENT
