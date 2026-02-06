from database import Base
#from sqlalchemy import column,integer,string
from sqlalchemy import Column, Integer, String, Boolean, DateTime,ForeignKey,UniqueConstraint
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship
from typing import List
#from sqlalchemy.sql.sqltypes import TIME_STAMP

#### just intiating the database structure 
class Post(Base):
    __tablename__ = "posts"    # whatever the column in the data that should be avail in this schema . 

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=text('now()'),nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner=relationship("user")
class user(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(DateTime,server_default=text('now()'),nullable=False)

class vote(Base):
    __tablename__ = "votes"

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True
    )
    post_id = Column(
        Integer,
        ForeignKey("posts.id", ondelete="CASCADE"),
        primary_key=True
    )
class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    post_id = Column(
        Integer,
        ForeignKey("posts.id", ondelete="CASCADE"),
        nullable=False
    )
    created_at = Column(DateTime, server_default=text('now()'),nullable=False) 
    #no nee to restrict the use ;;;  he can comment onsame post as many times he need 
    # we can also slve this problem that enable the ralation with (unique keys )


    # Relationships (optional but recommended)
    user = relationship("user")
    post = relationship("Post")

