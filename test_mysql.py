from sqlalchemy import create_engine

engine = create_engine(
        "mysql+pymysql://talentjr:Samarth%4023@127.0.0.1:3306/talentjr_ai"

        )

conn = engine.connect()

print("Connected Successfully")

conn.close()
