from database.db import SessionLocal
from database.models import Article
from agents.image_agent import ImageAgent

db = SessionLocal()

agent = ImageAgent()

articles = (
    db.query(Article)
      .filter(Article.image_prompt == None)
      .limit(1)
      .all()
)

for article in articles:

    prompt = agent.generate_prompt(
        article.topic,
        article.content
    )

    article.image_prompt = prompt
    article.image_status = "pending"

db.commit()

print("Image Prompts Generated")
