from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus

password = quote_plus("Samarth@23")

DATABASE_URL = (
    f"mysql+pymysql://talentjr:{password}@127.0.0.1:3306/talentjr_ai"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
