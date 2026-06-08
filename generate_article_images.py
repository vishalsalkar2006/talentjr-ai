import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

from database.db import SessionLocal
from database.models import Article

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

db = SessionLocal()

os.makedirs("images", exist_ok=True)

articles = (
    db.query(Article)
      .filter(Article.image_status == "pending")
      .limit(1)
      .all()
)

for article in articles:

    print(f"Generating image for: {article.topic}")

    try:

        result = client.images.generate(
            model="gpt-image-1",
            prompt=article.image_prompt,
            size="1024x1024"
        )

        image_base64 = result.data[0].b64_json

        image_bytes = base64.b64decode(
            image_base64
        )

        filename = f"{article.id}.png"

        filepath = os.path.join(
            "images",
            filename
        )

        with open(filepath, "wb") as f:
            f.write(image_bytes)

        article.image_url = filepath
        article.image_status = "generated"

        db.commit()

        print(f"Saved: {filepath}")

    except Exception as e:

        article.image_status = "failed"

        db.commit()

        print("Error:")
        print(str(e))

print("Done")
