import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from app.models import Base

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]
engine = create_engine(DATABASE_URL, echo=True)

if __name__ == "__main__":
    Base.metadata.create_all(engine)