from .database import Base
from .database import engine
from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP,ForeignKey
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship





class Post(Base):

    __tablename__ = 'posts'

    id = Column(Integer,primary_key=True,nullable=False) # Dataypes we need to put here
    title = Column(String,nullable=False)
    content = Column(String,nullable=False)
    published = Column(Boolean,server_default='TRUE',nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner = relationship("User") # class User below 
    alembic_test= Column(String,nullable=False)
    alembic_test2= Column(String,nullable=False)


class User(Base):
    __tablename__ =  'users'
    id = Column(Integer,primary_key=True,nullable=False)
    email = Column(String,nullable=False,unique=True)
    password = Column(String,nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))

class AlembicTest(Base):
    __tablename__ =  'ALEMBIC TABLE'
    id = Column(Integer,primary_key=True,nullable=False)
    email = Column(String,nullable=False,unique=True)
    password = Column(String,nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    hAi= Column(String,nullable=False)




