#!/bin/bash

echo "📁 创建缺失的文件..."

# 创建 services 目录下的文件
cat > services/llm_service.py << 'EOF'
import requests

class LocalLLMService:
    def __init__(self, model="qwen2.5:7b"):
        self.model = model
        self.api_url = "http://localhost:11434/api/generate"
    
    def generate(self, prompt: str) -> str:
        response = requests.post(
            self.api_url,
            json={"model": self.model, "prompt": prompt, "stream": False},
            timeout=60
        )
        if response.status_code == 200:
            return response.json()['response']
        else:
            raise Exception(f"LLM failed: {response.status_code}")
EOF

cat > services/tts_service.py << 'EOF'
import subprocess
import os

class GPTSoVITSService:
    def __init__(self, reference_audio: str, reference_text: str):
        self.reference_audio = os.path.abspath(reference_audio)
        self.reference_text = reference_text
        self.sovits_path = "/app/GPT-SoVITS"
    
    def generate(self, text: str, output_path: str, language: str = "ko") -> str:
        # TTS 生成逻辑
        return output_path
EOF

cat > services/video_service.py << 'EOF'
import subprocess
import os
import glob

class SadTalkerService:
    def __init__(self, source_image: str):
        self.source_image = os.path.abspath(source_image)
        self.sadtalker_path = "/app/SadTalker"
        self.result_dir = "/app/results"
    
    def generate(self, audio_path: str) -> str:
        # 视频生成逻辑
        pass
EOF

# 创建 .dockerignore
cat > .dockerignore << 'EOF'
__pycache__/
*.py[cod]
.Python
venv/
.git/
.vscode/
*.log
my_voice.m4a
convert_audio.py
DockerfileABC
EOF

echo "✅ 所有文件创建完成！"
