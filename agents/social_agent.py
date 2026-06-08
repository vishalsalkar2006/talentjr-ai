from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

class SocialAgent:

    
    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, topic, article):

        prompt = f"""
    ```

    Create social media content for this educational article.

    Return JSON only.

    {{
    "facebook":"",
    "linkedin":"",
    "instagram":"",
    "twitter":""
    }}

    Topic:
    {topic}

    Article:
    {article[:3000]}
    """

    
        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text
    
