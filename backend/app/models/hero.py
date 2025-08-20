from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base

class Hero(Base):
    __tablename__ = "heroes"
    
    name = Column(String(100), nullable=False)
    hero_type = Column(String(50), nullable=False)  # warrior, mage, archer
    
    # Compétences
    combat_skill = Column(Integer, default=1)
    strategy_skill = Column(Integer, default=1)
    leadership_skill = Column(Integer, default=1)
    
    # Capacités
    army_size_max = Column(Integer, default=10)
    health = Column(Integer, default=100)
    
    # Expérience
    level = Column(Integer, default=1)
    experience = Column(Integer, default=0)
    
    # Relation avec la ville
    city_id = Column(UUID(as_uuid=True), ForeignKey("cities.id"))
    city = relationship("City", back_populates="heroes")