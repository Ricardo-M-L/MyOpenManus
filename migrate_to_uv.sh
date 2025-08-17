#!/bin/bash

# OpenManus - 从 pip 迁移到 uv 的脚本
# 使用方法: ./migrate_to_uv.sh

set -e

echo "🚀 OpenManus - 从 pip 迁移到 uv"
echo "=================================="

# 检查是否安装了 uv
if ! command -v uv &> /dev/null; then
    echo "❌ uv 未安装，正在安装..."

    # 检测操作系统
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        curl -LsSf https://astral.sh/uv/install.sh | sh
        echo "✅ uv 已安装，请重新运行此脚本"
        exit 0
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        curl -LsSf https://astral.sh/uv/install.sh | sh
        echo "✅ uv 已安装，请重新运行此脚本"
        exit 0
    elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
        # Windows
        echo "请在 Windows 上运行: powershell -c \"irm https://astral.sh/uv/install.ps1 | iex\""
        exit 1
    else
        echo "❌ 不支持的操作系统: $OSTYPE"
        echo "请手动安装 uv: https://docs.astral.sh/uv/getting-started/installation/"
        exit 1
    fi
fi

echo "✅ uv 已安装: $(uv --version)"

# 备份旧的虚拟环境
if [ -d ".venv" ] || [ -d "venv" ] || [ -d "env" ]; then
    echo "📦 备份旧的虚拟环境..."
    if [ -d ".venv" ]; then
        mv .venv .venv.backup.$(date +%Y%m%d_%H%M%S)
    fi
    if [ -d "venv" ]; then
        mv venv venv.backup.$(date +%Y%m%d_%H%M%S)
    fi
    if [ -d "env" ]; then
        mv env env.backup.$(date +%Y%m%d_%H%M%S)
    fi
    echo "✅ 旧环境已备份"
fi

# 清理缓存
echo "🧹 清理缓存..."
rm -rf build/ dist/ *.egg-info/ __pycache__/ .pytest_cache/ requirements.txt

# 生成锁文件
echo "🔒 生成依赖锁文件..."
uv lock

# 安装依赖
echo "📥 安装项目依赖..."
uv sync

# 安装开发依赖
echo "📥 安装开发依赖..."
uv sync --extra dev

# 验证安装
echo "✅ 验证安装..."
if uv run python -c "import app; print('✅ OpenManus 导入成功!')" 2>/dev/null; then
    echo "🎉 迁移完成！"
    echo ""
    echo "📋 常用命令:"
    echo "  uv run python main.py          # 运行主程序"
    echo "  uv run python run_mcp.py       # 运行 MCP 服务器"
    echo "  uv run python run_flow.py      # 运行 Flow"
    echo "  uv shell                       # 进入虚拟环境"
    echo "  make help                      # 查看所有可用命令"
    echo ""
    echo "📚 更多信息请查看 UV_README.md"
else
    echo "❌ 安装验证失败，请检查错误信息"
    exit 1
fi
