from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

class YouTubeAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, topic, article):

        prompt = f"""
You are a YouTube education content creator.

Create content for a YouTube video.

Return ONLY JSON.

{{
    "title":"",
    "description":"",
    "tags":"",
    "thumbnail_text":"",
    "script":""
}}

Topic:
{topic}

Article:
{article[:5000]}
"""

        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text