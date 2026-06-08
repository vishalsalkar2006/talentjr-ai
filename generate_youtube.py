from database.db import SessionLocal
from database.models import Article, YouTubeContent
from agents.youtube_agent import YouTubeAgent

import json

db = SessionLocal()

agent = YouTubeAgent()

articles = (
    db.query(Article)
      .filter(Article.fact_status == "approved")
      .limit(1)
      .all()
)

for article in articles:

    result = agent.generate(
        article.topic,
        article.content
    )

    data = json.loads(result)

    video = YouTubeContent(
        article_id=article.id,
        title=data["title"],
        description=data["description"],
        tags=data["tags"],
        thumbnail_text=data["thumbnail_text"],
        script=data["script"],
        status="draft"
    )

    db.add(video)

db.commit()

print("YouTube Content Generated")
