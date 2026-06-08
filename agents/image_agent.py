from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

class ImageAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate_prompt(self, topic, article):

        prompt = f"""
        Create a professional educational image prompt.

        Topic:
        {topic}

        Return only the image prompt.

        Article:
        {article[:2000]}
        """

        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text
