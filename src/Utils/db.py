from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine
from src.Utils.settings import settings

Base=declarative_base()
engine=create_engine(url=settings.DB_Conn)
sessionLocal=sessionmaker(bind=engine)

def get_db():
    session=sessionLocal()
    try:
        yield session
    finally:
        session.close()