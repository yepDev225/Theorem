from sqlalchemy import Column, String, Integer, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base

class City(Base):
    __tablename__ = "cities"
    
    name = Column(String(100), nullable=False)
    level = Column(Integer, default=1)
    
    # Ressources stockées
    resources = Column(JSON, default={
        "wood": 100,
        "stone": 50,
        "gold": 25,
        "oil": 0,
        "food": 50
    })

    position = Column(JSON, default={"x": 0, "y": 0})
    
    # Relation avec l'utilisateur
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    owner = relationship("User", back_populates="cities")
    
    # Relations
    buildings = relationship("Building", back_populates="city", cascade="all, delete-orphan")
    heroes = relationship("Hero", back_populates="city", cascade="all, delete-orphan")