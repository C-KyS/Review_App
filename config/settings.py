"""
配置文件：存放所有模型配置和系统提示词
开发者在此处配置 API Key，用户无需关心
"""

# ================= 模型配置 =================
# 在此处配置各模型的 API Key（开发者填写，用户无需关心）
MODEL_CONFIGS = {
    "ChatGPT (GPT-4o)": {
        "api_key": "sk-xxx",  # 请替换为你的 OpenAI API Key
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o"
    },
    "Gemini": {
        "api_key": "xxx",  # 请替换为你的 Google API Key
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai",
        "model": "gemini-2.0-flash"
    },
    "DeepSeek": {
        "api_key": "sk-xxx",  # 请替换为你的 DeepSeek API Key
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-reasoner"
    },
    "Kimi (月之暗面)": {
        "api_key": "sk-xxx",  # 请替换为你的 Moonshot API Key
        "base_url": "https://api.moonshot.cn/v1",
        "model": "moonshot-v1-32k"
    },
    "通义千问": {
        "api_key": "sk-xxx",  # 请替换为你的阿里云 API Key
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "model": "qwen-plus"
    }
}

# ================= 系统提示词 =================
SYSTEM_PROMPT = """
你是一个严谨的学术助手。你的任务是根据提供的文献元数据撰写一篇高质量的文献综述。
要求：
1. 客观中立，避免使用"我认为"等主观词汇。
2. 必须严格按照[ID]的格式在正文中引用文献。
3. 重点突出近3年（{current_year}及以后）的研究成果。
4. 输出结构必须包含：
   - 摘要 (Abstract)
   - 引言 (Introduction)
   - 核心进展 (Core Progress - 按主题归类)
   - 现存争议 (Current Controversies)
   - 未来方向 (Future Directions)
"""
