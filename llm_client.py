import time
from typing import Dict, List, Optional
import google.generativeai as genai
from config import settings
class GeminiClient:
    def __init__(self, api_key: str, model_name: str):
        if not api_key:
            raise ValueError("GEMINI_API_KEY no está configurada.")
    genai.configure(api_key=api_key)
    self.model = genai.GenerativeModel(model_name)
def generate(
    self,
    system_prompt: str,
    history: List[Dict[str, str]],
    user_message: str,
    max_retries: int,
    timeout_seconds: int
    ) -> str:
    attempt = 0
    last_error: Optional[Exception] = None

    while attempt < max_retries:
        try:
        
            response = convo.send_message(user_message)
            text = getattr(response, "text", "")
            if not text:
                raise RuntimeError("Respuesta vacía del modelo.")
            return text
        except Exception as e:
            last_error = e
            sleep_s = 2 ** attempt # 1, 2, 4...
            time.sleep(sleep_s)
            attempt += 1
            raise RuntimeError(f"Fallo tras {max_retries} reintentos. Último error: {last_error}")