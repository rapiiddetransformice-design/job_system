from dataclasses import dataclass
from typing import Optional, Dict

@dataclass
class Application:
    id: Optional[int]
    company: str
    position: str
    description: str
    analysis: Dict
    cv: str
    lm: str
    application_mode: str
    email: Optional[str]
    status: str
    feedback: Optional[Dict]