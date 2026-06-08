from pydantic import BaseModel, field_validator
from app.simulation.results.variables import (
    ALL_OUTPUTS
)

class OutputSelection(BaseModel):

    variables: list[str]

    @field_validator("variables")
    @classmethod
    def validate_variables(cls, values):

        

        invalid = [
        variable
        for variable in values
        if variable not in ALL_OUTPUTS
    ]

        if invalid:
            raise ValueError(
                f"Invalid output variable(s): {invalid}"
            )

        return values