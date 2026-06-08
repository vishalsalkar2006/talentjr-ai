from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

class ContentAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, topic):

        prompt = f"""
        Write a student-friendly educational article.

        Topic: {topic}

        Include:
        - Introduction
        - Key Concepts
        - Examples
        - Summary

        Minimum 500 words.
        """

        response = self.client.responses.create(
            model="gpt-5",
            input=prompt
        )

        return response.output_text
