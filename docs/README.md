# 简历智能解析与造假检测系统

## 项目介绍

这是一个基于大语言模型的简历自动解析与造假检测系统，能够：
- 🔍 自动提取简历中的关键信息（姓名、联系方式、教育背景、工作经历等）
- 🚨 检测简历中的潜在造假行为（时间线矛盾、技能夸大等）
- 📊 生成风险评分和详细的分析报告
- 🌐 支持 PDF 和 DOCX 格式的简历上传

## 技术栈

- **后端**: Python 3.9+
- **Web框架**: Streamlit
- **AI模型**: 阿里百炼 (Qwen)
- **文档处理**: PDFPlumber, python-docx
- **可视化**: Plotly

## 快速开始

### 方法一：使用启动脚本（推荐）

```bash
cd /Users/kylezhang/Documents/jianli/resume_system
./start.sh
```

### 方法二：手动启动

1. **激活虚拟环境**
   ```bash
   cd /Users/kylezhang/Documents/jianli/resume_system
   source venv/bin/activate
   ```

2. **启动应用**
   ```bash
   streamlit run app.py
   ```

3. **访问应用**
   
   在浏览器中打开: http://localhost:8501

## 使用说明

1. 打开浏览器访问 http://localhost:8501
2. 在侧边栏配置模型参数（默认已配置阿里百炼）
3. 上传简历文件（支持 PDF/DOCX）
4. 点击"分析简历"按钮
5. 查看分析结果和风险报告

## 测试数据

项目已包含一个示例简历文件：`sample_resume.docx`，可直接用于测试。

## 配置说明

- **模型提供商**: 阿里百炼 (Qwen)
- **模型名称**: qwen-plus
- **API Token**: 已预配置（sk-a10b9ded248e4013a9c6bc1521ed3800）

## 常见问题

**Q: 如何停止服务？**
A: 在终端按 `Ctrl + C`

**Q: 端口被占用怎么办？**
A: 运行 `pkill -f streamlit` 关闭所有 Streamlit 进程

**Q: 分析超时怎么办？**
A: 系统已设置 120 秒超时，如果仍超时，请检查网络连接或使用演示模式

## 项目结构

```
resume_system/
├── app.py              # 主应用程序
├── start.sh            # 启动脚本
├── requirements.txt    # 依赖列表
├── style.css          # 自定义样式
├── create_sample.py   # 生成测试简历
├── sample_resume.docx # 示例简历
└── venv/              # 虚拟环境
```

## 开发者

如需修改或扩展功能，请编辑 `app.py` 文件。Streamlit 支持热重载，代码修改后会自动更新页面。
