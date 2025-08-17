.PHONY: help install install-dev install-docs clean test lint format check build run

help: ## 显示帮助信息
	@echo "OpenManus - 使用uv管理的Python项目"
	@echo ""
	@echo "可用命令:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## 安装项目依赖
	uv sync

install-dev: ## 安装开发依赖
	uv sync --extra dev

install-docs: ## 安装文档依赖
	uv sync --extra docs

clean: ## 清理构建文件
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

test: ## 运行测试
	uv run pytest

test-cov: ## 运行测试并生成覆盖率报告
	uv run pytest --cov=app --cov-report=html --cov-report=term

lint: ## 运行代码检查
	uv run flake8 app/
	uv run mypy app/

format: ## 格式化代码
	uv run black app/
	uv run isort app/

check: ## 运行所有检查（格式化、检查、测试）
	$(MAKE) format
	$(MAKE) lint
	$(MAKE) test

build: ## 构建项目
	uv build

run: ## 运行主程序
	uv run python main.py

run-mcp: ## 运行MCP服务器
	uv run python run_mcp.py

run-flow: ## 运行Flow
	uv run python run_flow.py

shell: ## 进入虚拟环境shell
	uv shell

add: ## 添加新的依赖包 (使用: make add PKG=package_name)
	@if [ -z "$(PKG)" ]; then echo "请指定包名: make add PKG=package_name"; exit 1; fi
	uv add $(PKG)

add-dev: ## 添加新的开发依赖包 (使用: make add-dev PKG=package_name)
	@if [ -z "$(PKG)" ]; then echo "请指定包名: make add-dev PKG=package_name"; exit 1; fi
	uv add --dev $(PKG)

remove: ## 移除依赖包 (使用: make remove PKG=package_name)
	@if [ -z "$(PKG)" ]; then echo "请指定包名: make remove PKG=package_name"; exit 1; fi
	uv remove $(PKG)

update: ## 更新所有依赖
	uv lock --upgrade

show: ## 显示项目信息
	uv pip show openmanus

tree: ## 显示依赖树
	uv tree
