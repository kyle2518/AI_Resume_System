# 简历智能解析与造假检测系统 v2.0 Pro

这是一个企业级简历分析与风险检测系统，基于大语言模型（LLM）与 OCR 技术，能够自动提取简历关键信息并深度挖掘潜在的造假行为。

## ✨ 核心功能

- **多格式支持**: PDF, DOCX, JPG, PNG
- **智能 OCR**: 自动识别图片中的文字（支持中英文）
- **AI 深度分析**: 
  - 🔍提取个人信息、教育背景、工作经历
  - 🚨检测时间线矛盾、技能夸大、文本异常
  - 📊生成多维度风险评分报告
- **模块化架构**: 清晰的分层设计 (Core, UI, Config)，易于扩展

## 🚀 快速开始

### 方式一：一键启动 (推荐)

```bash
# 进入项目根目录
cd /Users/kylezhang/Documents/jianli/resume_system

# 运行启动脚本 (自动处理环境与依赖)
./scripts/start.sh
```

### 方式二：手动开发模式

```bash
# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动应用
streamlit run app/main.py
```

## 📂 项目结构

```text
resume_system/
├── app/                    # 核心源代码
│   ├── config/             # 系统配置 (API Key, Prompts)
│   ├── core/               # 业务逻辑 (Parser, Analyzer)
│   ├── ui/                 # 界面组件 (Layout, Components)
│   └── main.py             # 程序入口
├── static/                 # 静态资源
│   ├── css/                # 样式文件
│   └── examples/           # 示例简历
├── scripts/                # 工具脚本
│   └── start.sh            # 智能启动脚本
├── docs/                   # 项目文档
│   └── README.md           # 详细说明
├── requirements.txt        # 依赖列表
└── venv/                   # 虚拟环境
```

## ⚙️ 配置说明

系统配置位于 `app/config/settings.py`，支持以下模型提供商：
- **阿里百炼 (Qwen)** (默认)
- DeepSeek
- OpenAI

您也可以在 Web 界面侧边栏动态修改 API Key 和模型名称。

## 🛠️ 常见问题

**Q: 启动时提示 `streamlit: command not found`?**  
A: 请运行 `./scripts/start.sh`，脚本会自动检测并尝试激活虚拟环境。

**Q: OCR 识别速度慢?**  
A: 首次运行 OCR 时需要下载模型文件，后续运行速度会显著提升。建议使用 GPU 环境以获得最佳性能。

**Q: 分析结果显示“演示模式”?**  
A: 请在侧边栏输入有效的 API Key。如果没有 Key，系统将使用内置的模拟数据展示分析效果。
