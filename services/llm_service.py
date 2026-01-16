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
