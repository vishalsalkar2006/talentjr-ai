from database.db import SessionLocal
from database.models import Article

db = SessionLocal()

article = (
    db.query(Article)
      .order_by(Article.id.desc())
      .first()
)

print(article.topic)

print(article.content[:1000])
