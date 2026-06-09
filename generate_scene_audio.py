import os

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
    "media/audio",
    exist_ok=True
)

scenes = (
    db.query(VideoScene)
      .filter(VideoScene.audio_url == None)
      .order_by(VideoScene.scene_number)
      .all()
)

for scene in scenes:

    try:

        filename = f"scene_{scene.id}.mp3"

        filepath = os.path.join(
            "media/audio",
            filename
        )

        with client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=scene.narration
        ) as response:

            response.stream_to_file(
                filepath
            )

        scene.audio_url = filepath
        scene.audio_status = "generated"

        db.commit()

        print(
            f"Saved {filepath}"
        )

    except Exception as e:

        print(str(e))

        scene.audio_status = "failed"

        db.commit()

print("Audio Generation Complete")
