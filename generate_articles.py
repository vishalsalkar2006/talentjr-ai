from database.db import SessionLocal
from database.models import Topic, Article

from agents.content_agent import ContentAgent

db = SessionLocal()

content_agent = ContentAgent()

topics = (
    db.query(Topic)
      .filter(Topic.status == "new")
      .limit(5)
      .all()
)

for topic in topics:

    print(f"Generating {topic.topic}")

    content = content_agent.generate(
        topic.topic
    )

    article = Article(
        topic=topic.topic,
        content=content,
        score=0,
        status="draft"
    )

    db.add(article)

    topic.status = "generated"

db.commit()

print("Done")
