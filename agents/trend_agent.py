import os
import requests
from dotenv import load_dotenv

load_dotenv()

class TrendAgent:

    def get_topics(self):

        keywords = [
            "CBSE Class 6 Science",
            "CBSE Class 10 Science",
            "NEET Biology",
            "JEE Physics"
        ]

        topics = []

        headers = {
            "X-API-KEY": os.getenv("SERPER_API_KEY"),
            "Content-Type": "application/json"
        }

        for keyword in keywords:

            response = requests.post(
                "https://google.serper.dev/search",
                headers=headers,
                json={"q": keyword}
            )

            data = response.json()

            for item in data.get("organic", [])[:3]:
                topics.append(item["title"])

        return list(set(topics))
