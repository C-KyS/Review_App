"""
LLM 客户端模块：负责与大语言模型 API 交互
"""
import openai
from datetime import datetime
from typing import Dict, Optional

from config.settings import SYSTEM_PROMPT


class LLMClient:
    """大语言模型客户端"""
    
    def __init__(self, model_config: Dict[str, str]):
        """
        初始化 LLM 客户端
        
        Args:
            model_config: 模型配置字典，包含 api_key, base_url, model
        """
        self.model_config = model_config
        self.client = self._create_client()
    
    def _create_client(self) -> Optional[openai.OpenAI]:
        """创建 OpenAI 兼容客户端"""
        api_key = self.model_config.get("api_key")
        
        if not api_key or api_key == "sk-xxx":
            return None
        
        client_kwargs = {"api_key": api_key}
        
        base_url = self.model_config.get("base_url")
        if base_url:
            client_kwargs["base_url"] = base_url
        
        return openai.OpenAI(**client_kwargs)
    
    def generate_review(self, paper_context: str) -> str:
        """
        生成文献综述
        
        Args:
            paper_context: 处理后的论文上下文文本
            
        Returns:
            str: 生成的综述正文
        """
        if not self.client:
            return "⚠️ 错误：该模型的 API Key 尚未配置，请联系开发者在代码中配置。"
        
        current_year = datetime.now().year
        model_name = self.model_config.get("model", "gpt-4o")
        
        prompt = self._build_prompt(paper_context)
        
        try:
            response = self.client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT.format(current_year=current_year)},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3  # 降低温度以保证严谨性
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"生成出错: {e}"
    
    def _build_prompt(self, paper_context: str) -> str:
        """构建用户提示词"""
        return f"""
    基于以下提供的文献摘要（已标注ID），撰写一篇完整的文献综述。
    
    文献数据：
    {paper_context}
    
    写作要求：
    1. 逻辑结构：背景 -> 核心进展 -> 现存争议 -> 未来方向。
    2. 引用规范：在提及具体观点、数据或方法时，必须在句末标注[ID]。
    3. 权重：给予标记为(Recent Study)的文献更高的权重，在"核心进展"中优先描述。
    4. 语言：中文，学术风格。
    """
