from database.db import SessionLocal
from database.models import Article, SocialPost
from agents.social_agent import SocialAgent
import json

db = SessionLocal()

agent = SocialAgent()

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

    for platform in [
        "facebook",
        "linkedin",
        "instagram",
        "twitter"
    ]:

        post = SocialPost(
            article_id=article.id,
            platform=platform,
            content=data[platform],
            status="draft"
        )

        db.add(post)

db.commit()

print("Social Posts Generated")
