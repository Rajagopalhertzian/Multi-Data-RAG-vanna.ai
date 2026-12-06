from openai import OpenAI
from backend.core.config import settings

class GroqLLM:
    """Groq inference through its OpenAI-compatible Chat Completions API."""
    def __init__(self):
        if not settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY is not configured; add it to .env.")
        self.client=OpenAI(api_key=settings.groq_api_key,base_url="https://api.groq.com/openai/v1")
    def complete(self,system:str,user:str,temperature:float=0.0)->str:
        out=self.client.chat.completions.create(
            model=settings.groq_model,temperature=temperature,
            messages=[{"role":"system","content":system},{"role":"user","content":user}])
        return out.choices[0].message.content or ""
