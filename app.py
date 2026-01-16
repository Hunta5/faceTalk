# import gradio as gr
# import os
# import subprocess
# import uuid

# # 输出目录
# OUTPUT_DIR = "outputs"
# os.makedirs(OUTPUT_DIR, exist_ok=True)

# # 默认头像
# DEFAULT_FACE = "face.jpg"

# # TTS 语音生成函数
# def tts(text: str, voice_model="models/zh_CN-huayan-medium.onnx"):
#     audio_file = os.path.join(OUTPUT_DIR, f"{uuid.uuid4()}.wav")
#     # 调用 Piper 命令行生成语音
#     cmd = [
#         "piper",
#         "-m", voice_model,
#         "-o", audio_file,
#         "-t", text
#     ]
#     subprocess.run(cmd, check=True)
#     return audio_file

# # 生成说话视频函数（SadTalker）
# def talking_face(image, text):
#     # 保存上传的头像
#     face_path = os.path.join(OUTPUT_DIR, f"{uuid.uuid4()}.jpg")
#     image.save(face_path)

#     # 生成语音
#     audio_path = tts(text)

#     # 输出视频路径
#     video_path = os.path.join(OUTPUT_DIR, f"{uuid.uuid4()}.mp4")

#     # 调用 SadTalker 命令行
#     cmd = [
#         "python3",
#         "SadTalker/inference_main.py",
#         "--source_image", face_path,
#         "--driving_audio", audio_path,
#         "--output", video_path
#     ]
#     subprocess.run(cmd, check=True)

#     return video_path

# # Gradio 前端
# with gr.Blocks() as demo:
#     gr.Markdown("## 人脸说话 Demo")
#     with gr.Row():
#         with gr.Column():
#             face_input = gr.Image(label="上传头像", type="pil")
#             text_input = gr.Textbox(label="输入文字", placeholder="请输入你想说的话")
#             submit_btn = gr.Button("生成说话视频")
#         with gr.Column():
#             video_output = gr.Video(label="输出视频")

#     submit_btn.click(fn=talking_face, inputs=[face_input, text_input], outputs=video_output)

# demo.launch(server_name="0.0.0.0", server_port=7860)

import gradio as gr
import os
from services.llm_service import LocalLLMService
from services.tts_service import GPTSoVITSService
from services.video_service import SadTalkerService

# 配置
LANGUAGE = "ko"
MY_VOICE = "/app/data/my_voice.wav"
MY_FACE = "/app/data/my_face.jpg"
VOICE_TEXT = "안녕하세요. 저는 인공지능 디지털 휴먼입니다."

# 初始化服务
print("🚀 正在初始化服务...")
llm = LocalLLMService()
tts = GPTSoVITSService(MY_VOICE, VOICE_TEXT)
video_gen = SadTalkerService(MY_FACE)
print("✅ 所有服务初始化完成")

def answer_question(question: str):
    """完整流程"""
    try:
        # 1. 生成回答
        print(f"💭 思考中: {question}")
        answer = llm.generate(question)
        yield None, f"正在生成回答...\n\n{answer}"
        
        # 2. 生成语音
        print("🎤 生成语音中...")
        audio_path = "/app/results/temp_audio.wav"
        tts.generate(answer, audio_path, LANGUAGE)
        yield None, f"正在生成视频...\n\n{answer}"
        
        # 3. 生成视频
        print("🎬 生成视频中...")
        video_path = video_gen.generate(audio_path)
        yield video_path, answer
        
        print("✅ 完成！")
        
    except Exception as e:
        error_msg = f"❌ 错误: {str(e)}"
        print(error_msg)
        yield None, error_msg

# Gradio 界面
with gr.Blocks(title="本地数字人系统") as demo:
    gr.Markdown("# 🤖 AI 数字人问答系统")
    
    with gr.Row():
        question_input = gr.Textbox(
            label="提问",
            placeholder="输入你的问题...",
            lines=3
        )
    
    submit_btn = gr.Button("🚀 提交", variant="primary")
    
    with gr.Row():
        video_output = gr.Video(label="数字人回答")
        text_output = gr.Textbox(label="文字回答", lines=15)
    
    submit_btn.click(
        fn=answer_question,
        inputs=question_input,
        outputs=[video_output, text_output]
    )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
