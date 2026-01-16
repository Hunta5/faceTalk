#!/bin/bash
set -e  # 遇到错误立即退出

echo "🚀 启动 Talking Face 服务..."

# 1️⃣ 启动 Ollama 服务（后台）
ollama serve &
OLLAMA_PID=$!

# 2️⃣ 容器退出时 kill Ollama
trap "echo '🛑 停止 Ollama...'; kill $OLLAMA_PID" EXIT

# 等待 Ollama 启动
sleep 5

# 3️⃣ 检查 Ollama 模型
echo "📥 检查 Ollama 模型..."
if ! ollama list | grep -q "qwen2.5:7b"; then
    echo "🔽 下载 Qwen 模型（首次启动需要几分钟）..."
    ollama pull qwen2.5:7b
else
    echo "✅ 模型已存在"
fi

# 4️⃣ 检查 SadTalker 模型
echo "📥 检查 SadTalker 模型..."
mkdir -p /app/SadTalker/checkpoints
if [ ! -f "/app/SadTalker/checkpoints/mapping_00109-model.pth.tar" ]; then
    echo "🔽 下载 SadTalker 模型..."
    cd /app/SadTalker
    bash scripts/download_models.sh
    cd /app
else
    echo "✅ SadTalker 模型已存在"
fi

# 5️⃣ 检查 GPT-SoVITS 模型
echo "📥 检查 GPT-SoVITS 模型..."
mkdir -p /app/models/gpt-sovits
# 如果有下载命令，写在这里

# 6️⃣ 启动 Gradio 主应用（前台阻塞）
echo "🎬 启动 Gradio 应用..."
python3 /app/app.py
