from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class TechDecision(BaseModel):
    """מודל עבור החלטה טכנית שחולצה מהטקסט"""
    title: str = Field(description="כותרת ההחלטה")
    summary: str = Field(description="תמצית ההחלטה")
    priority: str = Field(description="דחיפות (high/medium/low)")
    date: str = Field(default_factory=lambda: datetime.now().isoformat(), description="זמן קבלת ההחלטה")

class ExtractionSchema(BaseModel):
    decisions: List[TechDecision]
    rules: List[str]