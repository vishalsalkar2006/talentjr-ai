from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Text, Float

class Base(DeclarativeBase):
    pass

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True)
    topic = Column(String(500))
    content = Column(Text)
    score = Column(Float)
    status = Column(String(50))
    seo_title = Column(String(255))
    meta_description = Column(Text)
    keywords = Column(Text)
    slug = Column(String(255))
    image_prompt = Column(Text)
    image_status = Column(String(50))
    image_url = Column(Text)
    fact_score = Column(Float)
    fact_status = Column(String(50))    


class Topic(Base):

    __tablename__ = "topics"

    id = Column(Integer, primary_key=True)

    topic = Column(String(500))

    source = Column(String(50))

    status = Column(String(50))

class SocialPost(Base):

    __tablename__ = "social_posts"

    id = Column(Integer, primary_key=True)

    article_id = Column(Integer)

    platform = Column(String(50))

    content = Column(Text)

    status = Column(String(50))

class YouTubeContent(Base):

    __tablename__ = "youtube_content"

    id = Column(Integer, primary_key=True)

    article_id = Column(Integer)

    title = Column(String(255))

    description = Column(Text)

    tags = Column(Text)

    thumbnail_text = Column(String(255))

    script = Column(Text)

    status = Column(String(50))

class VideoScene(Base):

    __tablename__ = "video_scenes"

    id = Column(Integer, primary_key=True)

    article_id = Column(Integer)

    scene_number = Column(Integer)

    scene_title = Column(String(255))

    narration = Column(Text)

    image_prompt = Column(Text)

    image_url = Column(Text)

    audio_url = Column(Text)