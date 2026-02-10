import streamlit as st
import json
import re
from openai import OpenAI
from app.config.settings import Settings

class ResumeAnalyzer:
    """AI 简历分析器"""
    
    def __init__(self, api_key: str, model_name: str, base_url: str):
        self.api_key = api_key
        self.model_name = model_name
        self.base_url = base_url

    def analyze(self, text: str) -> dict:
        """主入口：调用 LLM 进行简历分析"""
        if not self.api_key:
            return None
        
        try:
            client = OpenAI(
                api_key=self.api_key, 
                base_url=self.base_url,
                timeout=Settings.HTTP_TIMEOUT,
                max_retries=Settings.MAX_RETRIES
            )
            
            prompt = Settings.get_analysis_prompt(text)
            
            messages = [
                {"role": "system", "content": "你是一个有用的助手，只输出JSON格式的结果。"},
                {"role": "user", "content": prompt}
            ]
            
            # 调用 API
            response = client.chat.completions.create(
                model=self.model_name,
                messages=messages
            )
            
            return self._parse_response(response)
        
        except Exception as e:
            st.error(f"分析失败: {str(e)}")
            return None

    def _parse_response(self, response) -> dict:
        """解析 LLM 返回的 JSON 字符串"""
        if not response or not response.choices:
            return None
        
        content = response.choices[0].message.content.strip()
        
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            # 尝试修复 JSON 格式（如包裹在 ```json ``` 中）
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group(0))
                except json.JSONDecodeError:
                    pass
            
            st.error(f"AI 响应格式解析失败。原始内容: {content[:200]}...")
            return None

    @staticmethod
    def mock_analysis(text: str) -> dict:
        """模拟分析结果（用于无 API Key 场景）"""
        email = re.findall(r'[\w\.-]+@[\w\.-]+', text)
        phone = re.findall(r'(\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-\.\s]??\d{4}|\d{3}[-\.\s]??\d{4})', text)
        
        return {
            "personal_info": {
                "name": "模拟候选人 (Demo Mode)",
                "email": email[0] if email else "Not Found",
                "phone": phone[0] if phone else "Not Found"
            },
            "education": [
                {"school": "演示科技大学", "degree": "计算机科学学士", "year": "2018-2022"}
            ],
            "work_experience": [
                {"company": "虚拟科技有限公司", "role": "高级开发工程师", "duration": "2022-至今"},
                {"company": "初创模拟公司", "role": "软件开发实习生", "duration": "2021-2022"}
            ],
            "risk_analysis": {
                "score": 45,
                "flags": [
                    {"validity": "中", "issue": "时间线重叠", "details": "2022年存在两份工作的重叠时间。"},
                    {"validity": "低", "issue": "技能描述模糊", "details": "提到'精通'某些技能但未提供具体项目证明。"}
                ],
                "timeline_inconsistencies": ["2022年工作转换不明确"],
                "skills_check": ["'精通 Python' 但项目经验较少"],
                "text_anomalies": ["无明显异常"],
                "summary": "这是一个基于规则的演示分析结果，仅供展示 UI 效果。请配置有效的 API Key 以获得真实的 AI 分析报告。"
            }
        }
