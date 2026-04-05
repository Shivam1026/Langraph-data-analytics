from openai import OpenAI
from config.settings import get_settings

settings = get_settings()

class ModelInference:
    def __init__(self):
        self.client = OpenAI(api_key=settings.api_key)
        self.model = settings.model_name_1

    def generate(self, prompt: str, max_length: int = 300):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful data assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_length
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

# Singleton instance
inference_engine = ModelInference()
