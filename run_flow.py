import asyncio
import time

from app.agent.data_analysis import DataAnalysis
from app.agent.manus import Manus
from app.config import config
from app.flow.flow_factory import FlowFactory, FlowType
from app.logger import logger


async def run_flow():
    """运行智能体流程的主函数。"""
    # 初始化智能体字典
    agents = {
        "manus": Manus(),
    }
    # 如果配置中启用了数据分析智能体，则添加它
    if config.run_flow_config.use_data_analysis_agent:
        agents["data_analysis"] = DataAnalysis()
    try:
        # 获取用户输入的提示
        prompt = input("请输入您的提示: ")

        # 检查提示是否为空
        if prompt.strip().isspace() or not prompt:
            logger.warning("提供了空的提示。")
            return

        # 创建流程实例
        flow = FlowFactory.create_flow(
            flow_type=FlowType.PLANNING,
            agents=agents,
        )
        logger.warning("正在处理您的请求...")

        try:
            # 记录开始时间
            start_time = time.time()
            # 执行流程，设置1小时超时
            result = await asyncio.wait_for(
                flow.execute(prompt),
                timeout=3600,  # 整个执行过程的60分钟超时
            )
            # 计算并记录执行时间
            elapsed_time = time.time() - start_time
            logger.info(f"请求在 {elapsed_time:.2f} 秒内处理完成")
            logger.info(result)
        except asyncio.TimeoutError:
            logger.error("请求处理在1小时后超时")
            logger.info(
                "操作因超时而终止。请尝试更简单的请求。"
            )

    except KeyboardInterrupt:
        logger.info("操作被用户取消。")
    except Exception as e:
        logger.error(f"错误: {str(e)}")


if __name__ == "__main__":
    asyncio.run(run_flow())
