from pydantic import BaseModel, Field
from typing import List
from .optimize_response import LocationSchema


class OptimizeRequest(BaseModel):
    locations: List[LocationSchema] = Field(description="Ubicaciones a entregar")
