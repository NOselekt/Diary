from sqlalchemy import Column, Integer, Text, DateTime, String, Boolean
from datetime import datetime

from backend.Base import Base

class Task(Base):
    '''
    Model class for Tasks Table
    '''
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    creation_date = Column(DateTime(timezone=True), default=datetime.now())
    content = Column(Text)
    is_marked = Column(Boolean, default=False)
