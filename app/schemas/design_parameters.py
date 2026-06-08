from pydantic import BaseModel, Field



class DesignParameters(BaseModel):

    negative_particle_radius: float = Field(
    ...,
    ge=1e-6,
    le=2e-5
    )

    positive_particle_radius: float = Field(
    ...,
    ge=1e-6,
    le=2e-5
    )
    
