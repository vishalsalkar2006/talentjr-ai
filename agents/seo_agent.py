from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

class SEOAgent:

    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, topic, article):

        prompt = f"""
        Generate SEO data for this educational article.

        Topic:
        {topic}

        Return JSON:

        {{
            "seo_title":"",
            "meta_description":"",
            "keywords":"",
            "slug":""
        }}

        Article:
        {article[:3000]}
        """

        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text
