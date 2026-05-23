from pydantic import BaseModel
from typing import List


class RiskAnalysis(BaseModel):
    client_name: str
    risk_level: str  # Low / Medium / High
    reasons: List[str]
    actions: List[str]