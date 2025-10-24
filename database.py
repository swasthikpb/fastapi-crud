import mysql.connector 
from mysql import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(255),index=True)
    email = Column(String(255), unique=True, index=True)
    todos = relationship("Todo",back_populates="owner")
    is_active = Column(Boolean,default=False)

def get_database_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="swasthik",
        database="mydatabase"
    )