from openai import OpenAI
from app.core.config import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


class LLMService:

    @staticmethod
    def get_response(user_message: str) -> str:

        response = client.responses.create(
            model=MODEL_NAME,
            input=user_message
        )

        return response.output_text