from datetime import datetime

class Settings:
    """系统配置类"""
    # 阿里云百炼配置
    ALIYUN: dict = {
        "BASE_URL": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "MODEL": "qwen-flash-character",
        "API_KEY": "sk-664f04754c8a4854bdba9de06d3e3be0"
    }

    # DeepSeek 配置
    DEEPSEEK: dict = {
        "BASE_URL": "https://api.deepseek.com",
        "MODEL": "deepseek-chat",
        "API_KEY": "sk-90d217c649984cabb8c91513b50c3d1f"
    }

    # OpenAI 配置
    OPENAI: dict = {
        "BASE_URL": "https://api.openai.com/v1",
        "MODEL": "gpt-3.5-turbo",
        "API_KEY": ""
    }

    # 通用 API 设置
    HTTP_TIMEOUT: float = 120.0  # seconds
    MAX_RETRIES: int = 2

    @staticmethod
    def get_analysis_prompt(text: str) -> str:
        """获取分析提示词"""
        return f"""
        你是一位专业的HR风险分析师。请分析以下简历文本，检测潜在的造假行为、不一致之处，并提取关键信息。
        
        简历文本：
        {text[:5000]}... (如果太长则截断)
        
        请返回一个JSON对象，结构如下：
        {{
            "personal_info": {{ "name": "...", "email": "...", "phone": "..." }},
            "education": [{{ "school": "...", "degree": "...", "year": "..." }}],  // 验证学校是否存在、是否知名
            "work_experience": [{{ "company": "...", "role": "...", "duration": "..." }}], // 验证公司是否存在、是否合理
            "risk_analysis": {{
                "score": 85,  // 0-100，100为高风险，0为安全
                "flags": [
                    {{ "validity": "高/中/低", "issue": "...", "details": "..." }} 
                ],
                "timeline_inconsistencies": ["..."], // 检查时间重叠、空档期、逻辑矛盾
                "skills_check": ["..."], // 检查技能声称是否与经历匹配、是否存在夸大
                "text_anomalies": ["..."], // 检查文本格式异常、语法错误等可能暗示复制粘贴的痕迹
                "summary": "..."
            }}
        }}

        请确保返回的JSON格式合法，并且所有内容使用中文。只返回JSON对象，不要其他文字。
        """
