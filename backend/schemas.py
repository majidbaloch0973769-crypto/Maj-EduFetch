from pydantic import BaseModel
from typing import List, Optional

class OpportunityItem(BaseModel):
    title: str
    link: str
    snippet: Optional[str] = None

class SearchResponse(BaseModel):
    query: str
    count: int
    data: List[OpportunityItem]