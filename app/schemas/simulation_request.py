from pydantic import BaseModel

from app.schemas.design_parameters import (
    DesignParameters
)

from app.schemas.experiment_protocol import (
    ExperimentProtocol
)

from app.schemas.output_selection import (
    OutputSelection
)


class SimulationRequest(BaseModel):

    model: str

    design_parameters: DesignParameters

    experiment_protocol: ExperimentProtocol

    output_selection: OutputSelection