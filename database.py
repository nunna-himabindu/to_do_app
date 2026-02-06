from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

#DATABASE_URL = "postgresql://postgres:Hima@007@localhost/fastapi"
DATABASE_URL = "postgresql://postgres:Hima%40007@localhost/fastapi"


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
