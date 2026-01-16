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
