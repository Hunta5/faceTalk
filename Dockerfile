FROM nvidia/cuda:11.8.0-runtime-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# ---------- 系统依赖 ----------
RUN apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    python3-dev \
    git \
    curl \
    wget \
    ffmpeg \
    zstd \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# ---------- pip ----------
RUN pip3 install --upgrade pip

# ---------- CUDA Torch（关键） ----------
RUN pip3 install \
    torch==2.0.1 \
    torchvision==0.15.2 \
    torchaudio==2.0.2 \
    --extra-index-url https://download.pytorch.org/whl/cu118

# ---------- Ollama ----------
RUN curl -fsSL https://ollama.com/install.sh | sh

# ---------- Python 依赖 ----------
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

# ---------- 项目代码 ----------
COPY . .

# ---------- GPT-SoVITS ----------
RUN if [ ! -d "GPT-SoVITS" ]; then \
    git clone https://github.com/RVC-Boss/GPT-SoVITS.git && \
    cd GPT-SoVITS && \
    pip3 install --no-cache-dir -r requirements.txt ; \
fi

# ---------- SadTalker ----------
RUN if [ ! -d "SadTalker" ]; then \
    git clone https://github.com/OpenTalker/SadTalker.git && \
    cd SadTalker && \
    pip3 install --no-cache-dir -r requirements.txt ; \
fi

# ---------- 目录 ----------
RUN mkdir -p /app/data /app/models /app/results

EXPOSE 7860 11434

RUN chmod +x start.sh

CMD ["./start.sh"]
