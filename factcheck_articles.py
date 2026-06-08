from database.db import SessionLocal
from database.models import Article
from agents.factcheck_agent import FactCheckAgent

import json

db = SessionLocal()

agent = FactCheckAgent()

articles = (
db.query(Article)
.filter(Article.fact_score == None)
.limit(5)
.all()
)

for article in articles:

    print(f"Checking: {article.topic}")

    result = agent.check(
        article.topic,
        article.content
    )

    data = json.loads(result)

    article.fact_score = data["fact_score"]

    article.fact_status = data["status"]

    db.commit()

    print("Fact Check Complete")

