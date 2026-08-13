from sqlalchemy import create_engine 
from sqlalchemy.orm import declarative_base,sessionmaker

DB_URL = "mysql+pymysql://root:123456@localhost:3306/auth_system_db"

engine = create_engine(DB_URL)

Base = declarative_base()

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit =False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db=SessionLocal()
    try: 
        yield db

    finally:
        db.close()
        