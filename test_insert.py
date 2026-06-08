from database.db import SessionLocal
from database.models import Article

db = SessionLocal()

article = Article(
    topic="CBSE Class 10 Science",
    content="Test content",
    score=9.5,
    status="draft"
)

db.add(article)
db.commit()

print("Article Saved")
