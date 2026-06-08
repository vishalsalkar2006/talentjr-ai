from database.db import SessionLocal
from database.models import Article
from agents.seo_agent import SEOAgent
import json

db = SessionLocal()

seo_agent = SEOAgent()

articles = (
    db.query(Article)
      .filter(Article.seo_title == None)
      .limit(5)
      .all()
)

for article in articles:

    result = seo_agent.generate(
        article.topic,
        article.content
    )

    data = json.loads(result)

    article.seo_title = data["seo_title"]
    article.meta_description = data["meta_description"]
    article.keywords = data["keywords"]
    article.slug = data["slug"]

db.commit()

print("SEO Updated")
