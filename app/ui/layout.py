import streamlit as st
import os
from app.config.settings import Settings

class Layout:
    @staticmethod
    def setup_page():
        """页面基础配置"""
        st.set_page_config(
            page_title="简历智能解析与造假检测系统 v2.0 Pro",
            page_icon="🕵️",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        # 加载 CSS
        Layout._load_css()
            
    @staticmethod
    def _load_css():
        """加载自定义样式文件"""
        css_path = os.path.join("static", "css", "style.css")
        if os.path.exists(css_path):
            with open(css_path) as f:
                st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
        else:
            st.warning(f"样式文件未找到: {css_path}")

    @staticmethod
    def render_header():
        """渲染页面头部"""
        st.title("📄 简历智能解析与造假检测系统")
        st.markdown(
            "上传简历 (支持 **PDF/DOCX/JPG/PNG** 格式) 以提取关键信息并检测潜在的造假风险。"
            "\n系统使用 **AI 模型** 分析技能、学历、工作经历的一致性，为您把关招聘风险。"
        )

    @staticmethod
    def render_sidebar():
        """渲染侧边栏配置"""
        st.sidebar.title("⚙️ 系统配置")
        st.sidebar.subheader("AI 模型设置")
        
        provider = st.sidebar.selectbox("选择模型提供商", ["阿里百炼 (Qwen)", "DeepSeek", "OpenAI"])
        
        default_api_key = ""
        default_base_url = Settings.ALIYUN["BASE_URL"]
        default_model = Settings.ALIYUN["MODEL"]
        
        if provider == "DeepSeek":
            default_base_url = Settings.DEEPSEEK["BASE_URL"]
            default_model = Settings.DEEPSEEK["MODEL"]
            default_api_key = Settings.DEEPSEEK["API_KEY"]
            
        elif provider == "OpenAI":
            default_base_url = Settings.OPENAI["BASE_URL"]
            default_model = Settings.OPENAI["MODEL"]
            default_api_key = Settings.OPENAI["API_KEY"]
            
        elif provider == "阿里百炼 (Qwen)":
            default_base_url = Settings.ALIYUN["BASE_URL"]
            default_model = Settings.ALIYUN["MODEL"]
            default_api_key = Settings.ALIYUN["API_KEY"]

        # 允许用户覆盖默认值
        api_key = st.sidebar.text_input("API Key", value=default_api_key, type="password", help="请输入您的 API Key，未输入将使用演示模式")
        base_url = default_base_url
        model_name = st.sidebar.text_input("模型名称", value=default_model)
        
        st.sidebar.divider()
        st.sidebar.info("v2.1.0 Build 2026")
        
        return {
            "api_key": api_key,
            "base_url": base_url,
            "model_name": model_name
        }
