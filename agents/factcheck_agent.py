from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

class FactCheckAgent:


    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def check(self, topic, article):

        prompt = f"""

        You are an educational fact-checking expert.

    Verify the article for:

    1. Scientific accuracy
    2. Mathematical accuracy
    3. Historical accuracy
    4. Educational suitability
    5. Incorrect statements

    Return ONLY JSON.

    Format:

    {{
    "fact_score": 0,
    "status": "approved",
    "issues": []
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
