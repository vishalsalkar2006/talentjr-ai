from agents.trend_agent import TrendAgent
from agents.content_agent import ContentAgent
from database.db import SessionLocal
from database.models import Article

trend_agent = TrendAgent()
content_agent = ContentAgent()

topics = trend_agent.get_topics()

db = SessionLocal()

for topic in topics[:5]:

    print(f"Generating: {topic}")

    content = content_agent.generate(topic)

    article = Article(
        topic=topic,
        content=content,
        score=0,
        status="draft"
    )

    db.add(article)

db.commit()

print("Done")
