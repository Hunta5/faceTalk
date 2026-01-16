from pydub import AudioSegment
import os

def convert_to_wav(input_file, output_file="my_voice.wav"):
    """
    转换任何音频格式到 WAV
    支持: m4a, mp3, aac, flac 等
    """
    print(f"📂 读取文件: {input_file}")
    
    # 自动识别格式
    audio = AudioSegment.from_file(input_file)
    
    # 转换为标准格式
    audio = audio.set_channels(1)  # 单声道
    audio = audio.set_frame_rate(22050)  # 采样率 22050Hz
    
    # 导出为 WAV
    audio.export(
        output_file,
        format="wav",
        parameters=["-ac", "1"]  # 单声道
    )
    
    print(f"✅ 转换完成: {output_file}")
    print(f"时长: {len(audio) / 1000:.2f} 秒")
    print(f"采样率: {audio.frame_rate} Hz")

if __name__ == "__main__":
    # 使用示例
    input_file = "my_voice.m4a"  # 从语音备忘录导出的文件
    
    if os.path.exists(input_file):
        convert_to_wav(input_file)
    else:
        print(f"❌ 文件不存在: {input_file}")
        print("请将语音备忘录的录音文件放在当前目录")
