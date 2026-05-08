from datetime import datetime

from pydantic import BaseModel


class ScanRequest(BaseModel):
    domain: str


class ScanResponse(BaseModel):
    id: int
    domain: str
    status: str
    result: dict
    created_at: datetime

    model_config = {"from_attributes": True}
