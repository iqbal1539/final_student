from sqlalchemy import Column, Integer,String

from database import Base

class Student(Base):
    __tablename__ = "students"
    id= Column (Integer, primary_key=True, autoincrement=True)
    roll= Column (String(50))
    session = Column(String(50))