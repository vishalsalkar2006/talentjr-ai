import os
import base64

from openai import OpenAI
from dotenv import load_dotenv

from database.db import SessionLocal
from database.models import VideoScene

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

db = SessionLocal()

os.makedirs(
    "media/images",
    exist_ok=True
)

scenes = (
    db.query(VideoScene)
      .filter(VideoScene.image_url == None)
      .all()
)

for scene in scenes:

    try:

        print(
            f"Generating Scene {scene.scene_number}"
        )

        result = client.images.generate(
            model="gpt-image-1",
            prompt=scene.image_prompt,
            size="1024x1024"
        )

        image_base64 = result.data[0].b64_json

        image_bytes = base64.b64decode(
            image_base64
        )

        filename = (
            f"scene_{scene.id}.png"
        )

        filepath = os.path.join(
            "media/images",
            filename
        )

        with open(filepath, "wb") as f:
            f.write(image_bytes)

        scene.image_url = filepath
        scene.image_status = "generated"

        db.commit()

        print(
            f"Saved {filepath}"
        )

    except Exception as e:

        print(str(e))

        scene.image_status = "failed"

        db.commit()

print("Done")