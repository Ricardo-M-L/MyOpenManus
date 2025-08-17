# OpenManus - UV 包管理指南

本项目已从传统的 pip 管理转换为使用 [uv](https://github.com/astral-sh/uv) 进行 Python 包管理。uv 是一个更快的 Python 包管理器和安装器。

## 安装 uv

### macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 使用 pip 安装
```bash
pip install uv
```

## 快速开始

### 1. 安装项目依赖
```bash
# 安装基本依赖
uv sync

# 安装开发依赖
uv sync --extra dev

# 安装文档依赖
uv sync --extra docs
```

### 2. 运行项目
```bash
# 运行主程序
uv run python main.py

# 运行 MCP 服务器
uv run python run_mcp.py

# 运行 Flow
uv run python run_flow.py
```

### 3. 进入虚拟环境
```bash
uv shell
```

## 使用 Makefile

我们提供了一个 Makefile 来简化常用操作：

```bash
# 查看所有可用命令
make help

# 安装依赖
make install

# 安装开发依赖
make install-dev

# 运行测试
make test

# 代码格式化
make format

# 代码检查
make lint

# 运行所有检查
make check

# 添加新依赖
make add PKG=package_name

# 添加开发依赖
make add-dev PKG=package_name

# 移除依赖
make remove PKG=package_name
```

## 常用 uv 命令

### 依赖管理
```bash
# 添加依赖
uv add package_name

# 添加开发依赖
uv add --dev package_name

# 移除依赖
uv remove package_name

# 更新依赖
uv lock --upgrade

# 同步依赖（安装/更新）
uv sync
```

### 运行命令
```bash
# 在虚拟环境中运行命令
uv run python script.py
uv run pytest
uv run black .

# 进入虚拟环境 shell
uv shell
```

### 项目信息
```bash
# 显示项目信息
uv show

# 显示依赖树
uv tree

# 构建项目
uv build
```

## 项目结构

```
OpenManus/
├── pyproject.toml      # 项目配置和依赖
├── uv.lock            # 锁定的依赖版本
├── .uv/               # uv 配置目录
│   └── uv.toml       # uv 项目配置
├── Makefile           # 便捷命令
├── requirements.txt   # 保留（兼容性）
└── setup.py          # 保留（兼容性）
```

## 从 pip 迁移

如果你之前使用 pip，现在可以：

1. **删除旧的虚拟环境**：
   ```bash
   rm -rf .venv/ venv/ env/
   ```

2. **使用 uv 创建新环境**：
   ```bash
   uv sync
   ```

3. **验证安装**：
   ```bash
   uv run python -c "import app; print('安装成功!')"
   ```

## 优势

使用 uv 的优势：

- **更快的安装速度**：比 pip 快 10-100 倍
- **更好的依赖解析**：更智能的依赖冲突解决
- **锁文件支持**：确保环境一致性
- **现代工具链**：支持最新的 Python 包管理标准
- **更好的缓存**：智能缓存减少重复下载

## 故障排除

### 常见问题

1. **uv 命令未找到**
   - 确保 uv 已正确安装
   - 重新加载 shell 环境

2. **依赖安装失败**
   ```bash
   # 清理并重新安装
   uv sync --reinstall
   ```

3. **版本冲突**
   ```bash
   # 查看依赖树
   uv tree

   # 更新到最新版本
   uv lock --upgrade
   ```

### 获取帮助
```bash
uv --help
uv add --help
uv run --help
```

## 贡献指南

当添加新依赖时：

1. 使用 uv 添加：
   ```bash
   uv add package_name
   ```

2. 提交锁文件：
   ```bash
   git add uv.lock pyproject.toml
   git commit -m "Add package_name dependency"
   ```

3. 更新文档（如需要）

## 更多信息

- [uv 官方文档](https://docs.astral.sh/uv/)
- [uv GitHub 仓库](https://github.com/astral-sh/uv)
- [PEP 621 - pyproject.toml 标准](https://peps.python.org/pep-0621/)
