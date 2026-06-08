from pydantic import BaseModel, Field


class ExperimentProtocol(BaseModel):

    discharge_rate: float = Field(
        ...,
        gt=0,
        le=10,
        description="Discharge rate [C]"
    )

    temperature: float = Field(
        ...,
        ge=-50,
        le=200,
        description="Temperature in Celsius"
    )

    cutoff_voltage: float = Field(
        ...,
        ge=2.0,
        le=4.5,
        description="Cutoff voltage [V]"
    )