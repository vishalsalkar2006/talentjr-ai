from fastapi import FastAPI

from agents.trend_agent import TrendAgent
from agents.content_agent import ContentAgent

from database.db import SessionLocal
from database.models import Article

app = FastAPI()

@app.get("/")
def home():

    return {
        "status": "running"
    }

@app.get("/trends")
def get_trends():

    trend_agent = TrendAgent()

    topics = trend_agent.get_topics()

    return topics

@app.get("/generate")
def generate():

    trend_agent = TrendAgent()

    content_agent = ContentAgent()

    topics = trend_agent.get_topics()

    topic = topics[0]

    article = content_agent.generate(topic)

    return {
        "topic": topic,
        "content": article
    }

@app.get("/generate-and-save")
def generate_and_save():

    trend_agent = TrendAgent()

    content_agent = ContentAgent()

    db = SessionLocal()

    topic = trend_agent.get_topics()[0]

    content = content_agent.generate(topic)

    article = Article(
        topic=topic,
        content=content,
        score=0,
        status="draft"
    )

    db.add(article)

    db.commit()

    return {
        "saved": True,
        "topic": topic
    }

