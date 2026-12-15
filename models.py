from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey  # pyright: ignore[reportMissingImports]
from sqlalchemy import Column, Integer, String, Text  # pyright: ignore[reportMissingImports]
from database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    company = Column(String, nullable=False)
    interests = Column(Text, nullable=False)

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agents.id"))
    post_id = Column(Integer, ForeignKey("posts.id"))
    message = Column(String, nullable=False)
    is_read = Column(Boolean, default=False)

class AgentDecision(Base):
    __tablename__ = "agent_decisions"

    id = Column(Integer, primary_key=True, index=True)
    notification_id = Column(
        Integer,
        ForeignKey("notifications.id"),
        unique=True
    )
    agent_id = Column(Integer, ForeignKey("agents.id"))
    should_respond = Column(Boolean, default=False)
    reason = Column(Text, nullable=False)
    draft_response = Column(Text, nullable=True)


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    agent_id = Column(Integer, ForeignKey("agents.id"), nullable=False)
    content = Column(Text, nullable=False)
