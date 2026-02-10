import streamlit as st
import pandas as pd
import plotly.graph_objects as go

class Components:
    @staticmethod
    def render_candidate_profile(info):
        """展示候选人个人信息"""
        st.subheader("📌 候选人档案")
        img = info.get('photo', 'https://via.placeholder.com/150')
        col_img, col_text = st.columns([1, 2])
        
        with col_img:
            # Placeholder for photo extraction
            pass 
        with col_text:
            st.metric("姓名", info.get("name", "N/A"))
            st.write(f"📧 邮箱: {info.get('email', 'N/A')}")
            st.write(f"📱 电话: {info.get('phone', 'N/A')}")
    
    @staticmethod
    def render_education_table(edu_list):
        """展示教育经历"""
        st.subheader("🎓 教育背景")
        if edu_list:
            df = pd.DataFrame(edu_list)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("未提取到教育经历")

    @staticmethod
    def render_work_table(work_list):
        """展示工作经历"""
        st.subheader("💼 工作经历")
        if work_list:
            df = pd.DataFrame(work_list)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("未提取到工作经历")
            
    @staticmethod
    def render_risk_score(score):
        """展示风险评分表"""
        st.subheader("⚠️ 造假风险评分")
        
        # Color logic
        color = "green"
        if score > 70:
            color = "red"
        elif score > 30:
            color = "orange"
            
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "风险等级 (0-100)"},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': color},
                'steps': [
                    {'range': [0, 30], 'color': "lightgreen"},
                    {'range': [30, 70], 'color': "lightyellow"},
                    {'range': [70, 100], 'color': "salmon"}
                ]
            }
        ))
        st.plotly_chart(fig, use_container_width=True)

    @staticmethod
    def render_risk_list(flags):
        """展示风险标记"""
        st.subheader("🚩 风险标记")
        if not flags:
            st.success("未检测到明显风险")
            return
            
        for flag in flags:
            severity = flag.get('validity', '中')
            icon = "🔴" if severity == "高" else "🟠" if severity == "中" else "🟡"
            st.error(f"{icon} **{flag.get('issue', '未知问题')}** ({severity})\n\n{flag.get('details', '')}")

    @staticmethod
    def render_text_anomalies(anomalies):
        """展示文本异常"""
        st.subheader("📝 文本异常检测")
        if anomalies:
            for item in anomalies:
                st.warning(f"⚠️ {item}")
        else:
            st.success("文本结构正常")
