from database.db import SessionLocal
from database.models import Article
from database.models import VideoScene

from agents.scene_agent import SceneAgent

import json

db = SessionLocal()

agent = SceneAgent()

article = (
    db.query(Article)
      .order_by(Article.id.desc())
      .first()
)

result = agent.generate(
    article.topic,
    article.content
)

data = json.loads(result)

for scene in data["scenes"]:

    video_scene = VideoScene(
        article_id=article.id,
        scene_number=scene["scene_number"],
        scene_title=scene["scene_title"],
        narration=scene["narration"],
        duration_seconds=scene["duration_seconds"],
        image_prompt=scene["image_prompt"]
    )

    db.add(video_scene)

db.commit()

print("Scenes Generated")
