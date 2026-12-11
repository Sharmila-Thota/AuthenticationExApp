from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
    
url="mysql+pymysql://root:Sharmila%403@localhost:3306/student_db3"

engine=create_engine(url)

Base=declarative_base()

SessionLocal=sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
    )
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()