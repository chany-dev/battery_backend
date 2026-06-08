from pydantic import BaseModel


class SimulationResponse(BaseModel):

    success: bool

    data: dict