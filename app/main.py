import streamlit as st
import pandas as pd
import json
import re

from app.core.parser import ResumeParser
from app.core.analyzer import ResumeAnalyzer
from app.ui.layout import Layout
from app.ui.components import Components

def main():
    # 1. 页面初始化
    Layout.setup_page()
    Layout.render_header()
    
    # 2. 系统配置
    config = Layout.render_sidebar()
    
    # 3. 实例化服务
    parser = ResumeParser()
    analyzer = ResumeAnalyzer(
        api_key=config['api_key'], 
        model_name=config['model_name'],
        base_url=config['base_url']
    )
    
    # 4. 文件上传处理
    uploaded_file = st.file_uploader(
        "Upload Resume", 
        type=["pdf", "docx", "jpg", "jpeg", "png"],
        help="支持 PDF, Word, 以及常见的图片格式"
    )
    
    if uploaded_file:
        file_info = parser.get_file_info(uploaded_file)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.info(f"📂 解析文件: {file_info['name']} ({file_info['size_kb']} KB)")
        
        # 5. 提取文本
        with st.spinner("🔄 文档引擎正在提取文本..."):
            text = parser.extract_text(uploaded_file)
            
        if not text.strip():
            st.error("无法提取文本，请检查文件是否为空或格式损坏。")
            return
            
        with st.expander("📝 查看提取的原始内容"):
            st.code(text[:2000] + "...")
            
        # 6. 智能分析入口
        analyze_btn = st.button("🚀 开始 AI 智能分析", use_container_width=True)
        if analyze_btn:
            with st.spinner("🤖 AI 正在深度分析简历，进行交叉验证与风险检测..."):
                if config['api_key']:
                    result = analyzer.analyze(text)
                else:
                    st.warning("⚠️ 未配置 API Key，正在使用演示数据进行展示")
                    import time
                    time.sleep(1.5)
                    result = analyzer.mock_analysis(text)
            
            # 7. 结果可视化
            if result:
                # 使用 Tabs 优化信息展示结构
                tab1, tab2, tab3 = st.tabs(["📊 综合分析报告", "⚠️ 风险详情", "👤 简历信息"])
                
                with tab1:
                    col_metrics_1, col_metrics_2 = st.columns([2, 1])
                    with col_metrics_1:
                        st.subheader("💡 分析摘要")
                        st.info(result.get('risk_analysis', {}).get('summary', '无摘要'))
                        
                    with col_metrics_2:
                        score = result.get('risk_analysis', {}).get('score', 0)
                        Components.render_risk_score(score)
                    
                with tab2:
                    flags = result.get('risk_analysis', {}).get('flags', [])
                    Components.render_risk_list(flags)
                    
                    st.divider()
                    
                    col_t1, col_t2 = st.columns([1, 1])
                    with col_t1:
                        st.markdown("#### ⏳ 时间线连贯性")
                        timeline = result.get('risk_analysis', {}).get('timeline_inconsistencies', [])
                        if timeline:
                            for t in timeline:
                                st.warning(f"🕒 {t}")
                        else:
                            st.success("✅ 时间线逻辑清晰")
                            
                    with col_t2:
                        st.markdown("#### 🛠️ 技能/文本一致性")
                        skills = result.get('risk_analysis', {}).get('skills_check', [])
                        anomalies = result.get('risk_analysis', {}).get('text_anomalies', [])
                        
                        if skills:
                            for s in skills:
                                st.info(f"🔧 {s}")
                        if anomalies:
                            for a in anomalies:
                                st.warning(f"⚠️ {a}")
                        
                        if not skills and not anomalies:
                             st.success("✅ 未发现明显异常")
                                
                with tab3:
                    personal = result.get('personal_info', {})
                    if personal:
                        st.markdown(f"**姓名**: {personal.get('name', 'N/A')}")
                        st.markdown(f"**电话**: {personal.get('phone', 'N/A')}")
                        st.markdown(f"**邮箱**: {personal.get('email', 'N/A')}")
                        
                    st.divider()
                    
                    st.markdown("#### 学历背景")
                    edu = result.get('education', [])
                    if edu:
                        st.table(pd.DataFrame(edu))
                    else:
                        st.write("无教育经历数据")
                        
                    st.markdown("#### 工作经历")
                    work = result.get('work_experience', [])
                    if work:
                        st.table(pd.DataFrame(work))
                    else:
                        st.write("无工作经历数据")

if __name__ == "__main__":
    main()
