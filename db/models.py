from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, Enum
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.UTC))

class ChatInteraction(Base):
    __tablename__ = "chat_interactions"
    id = Column(Integer, primary_key=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"))
    role = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.UTC))
    
class Cost(Base):
    __tablename__ = "costs"
    id = Column(Integer, primary_key=True)
    token_input = Column(Integer, nullable=False)
    token_output = Column(Integer, nullable=False)
    total_token = Column(Integer, nullable=False)
    input_price = Column(String, nullable=False)
    output_price = Column(String, nullable=False)
    total_price = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.UTC))
    

class FirstQuestion(Base):
    __tablename__ = "first_questions"
    id = Column(Integer, primary_key=True)
    question_language = Column(String, nullable=False)
    question_text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.UTC))