from agents.trend_agent import TrendAgent
from database.db import SessionLocal
from database.models import Topic

trend_agent = TrendAgent()

topics = trend_agent.get_topics()

db = SessionLocal()

for topic_name in topics:

    exists = (
        db.query(Topic)
        .filter(Topic.topic == topic_name)
        .first()
    )

    if not exists:

        topic = Topic(
            topic=topic_name,
            source="serper",
            status="new"
        )

        db.add(topic)

db.commit()

print("Topics Saved")
