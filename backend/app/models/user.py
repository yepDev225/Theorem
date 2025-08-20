from sqlalchemy import Column, String, Integer, Boolean, JSON
from sqlalchemy.orm import relationship
from .base import Base

class User(Base):
    __tablename__ = "users"
    
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Stats de jeu
    math_level = Column(Integer, default=1)
    total_xp = Column(Integer, default=0)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    
    # Relations
    game_sessions = relationship("GameSession", back_populates="player")
    cities = relationship("City", back_populates="owner", cascade="all, delete-orphan")