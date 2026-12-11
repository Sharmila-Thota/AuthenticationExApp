
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from utils.database import Base


class UserModel(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key=True)
    name = Column(String(40))
    username = Column(String(40), nullable=False)
    hash_password = Column(String(255), nullable=False)
    email = Column(String(40))

    # students = relationship("Student", back_populates="user")
    students = relationship("Student",back_populates="user",cascade="all, delete")

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    # user_id = Column(
    #     Integer,
    #     ForeignKey("user_table.id"),
    #     nullable=True
    # )
    user_id = Column(
    Integer,
    ForeignKey(
        "user_table.id",
        onupdate="CASCADE",
        ondelete="CASCADE"
    ),
    nullable=True
)

    user = relationship("UserModel", back_populates="students")

# from sqlalchemy import Column,String,Integer
# from utils.database import Base

# class UserModel(Base):
#     __tablename__="user_table"
#     id=Column(Integer,primary_key=True)
#     name=Column(String(40))
#     username=Column(String(40),nullable=False)
#     hash_password=Column(String(255),nullable=False)
#     email=Column(String(40))

# class Student(Base):
#     __tablename__ = "students"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String(100), nullable=False)
#     email = Column(String(100), unique=True, nullable=False)
