from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

class SceneAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, topic, article):

        prompt = f"""
You are an expert educational video creator.

Convert the article into exactly 8 educational video scenes.

Rules:

- Scene title max 8 words
- Narration 50-100 words
- Image prompt should describe ONE educational visual
- Suitable for CBSE / ICSE students
- Easy language
- Focus on learning
- Return ONLY JSON
- Duration between 20 and 40 seconds.

Format:

{{
  "scenes":[
    {{
      "scene_number":1,
      "scene_title":"",
      "narration":"",
      "image_prompt":"",
      "duration_seconds":""
    }}
  ]
}}

Topic:
{topic}

Article:
{article[:6000]}
"""

        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text
