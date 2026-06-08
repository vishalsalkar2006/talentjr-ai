import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = "https://google.serper.dev/search"

payload = {
    "q": "CBSE Class 10 Science"
}

headers = {
    "X-API-KEY": os.getenv("SERPER_API_KEY"),
    "Content-Type": "application/json"
}

response = requests.post(
    url,
    json=payload,
    headers=headers
)

print(response.json())
