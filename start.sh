#!/bin/bash

# 简历智能解析与造假检测系统 - 启动脚本
# 使用方法: ./scripts/start.sh 或在根目录运行 ./start.sh

# 获取脚本所在的目录 (scripts/)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# 判断当前是否在 scripts 目录下
if [[ "$SCRIPT_DIR" == *"scripts"* ]]; then
    # 如果脚本在 scripts 目录下，项目根目录是上一级
    PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
else
    # 如果脚本被移动到了根目录运行，当前目录即为项目根目录
    PROJECT_ROOT="$SCRIPT_DIR"
fi

cd "$PROJECT_ROOT"

echo "🚀 正在启动简历分析系统..."
echo "📂 项目根目录: $PROJECT_ROOT"

# 尝试激活虚拟环境
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "✅ 已激活虚拟环境 (venv)"
else
    echo "⚠️  未找到 venv/bin/activate，尝试使用系统环境..."
fi

# 检查端口占用
if lsof -i :8501 > /dev/null 2>&1; then
    echo "⚠️  端口 8501 已被占用，正在清理旧进程..."
    # 仅杀掉 python 相关的 streamlit 进程
    pkill -f "streamlit"
    sleep 2
fi

# 设置 PYTHONPATH
export PYTHONPATH="$PROJECT_ROOT:$PYTHONPATH"

# 启动应用
echo "✅ 环境准备就绪，正在启动服务..."
echo "---------------------------------------------------"
echo "🌐 请在浏览器访问对应的 Local URL"
echo "---------------------------------------------------"

# 运行主程序
if command -v streamlit &> /dev/null; then
    streamlit run app/main.py --server.port 8501
else
    echo "❌ 错误: 未找到 streamlit 命令。请确保已安装依赖: pip install -r requirements.txt"
    exit 1
fi
