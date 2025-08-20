from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import uuid

class CityBase(BaseModel):
    name: str

class CityCreate(CityBase):
    position: Optional[Dict[str, int]] = {"x": 0, "y": 0}

class CityUpdate(BaseModel):
    name: Optional[str] = None
    level: Optional[int] = None
    resources: Optional[Dict[str, int]] = None

class CityInDB(CityBase):
    id: uuid.UUID
    level: int
    resources: Dict[str, int]
    position: Dict[str, int]
    owner_id: uuid.UUID
    
    class Config:
        from_attributes = True
        