from fastapi import APIRouter, HTTPException

from app.schemas.simulation_request import SimulationRequest
from app.schemas.simulation_response import SimulationResponse
import traceback

from app.simulation.exceptions import (
    InvalidParameterError,
    InfeasibleExperimentError,
)


from app.simulation.models.spm import SPMSimulator
from app.simulation.services.runner import run_simulation
from app.simulation.services.extractor import extract_solution
from app.simulation.services.serializer import serialize_output


router = APIRouter()


@router.post(
    "/simulate",
    response_model=SimulationResponse,
)
def simulate(request: SimulationRequest):

    try:
        # -----------------------------
        # Validate request
        # -----------------------------

        simulator = SPMSimulator(
            temperature=request.experiment_protocol.temperature,
            rn=request.design_parameters.negative_particle_radius,
            rp=request.design_parameters.positive_particle_radius,
        )

        model, parameter_values = simulator.get_model()

        solution = run_simulation(
            model=model,
            parameter_values=parameter_values,
            discharge_rate=request.experiment_protocol.discharge_rate,
            cutoff_voltage=request.experiment_protocol.cutoff_voltage,
        )

        data = extract_solution(
        solution,
        request.output_selection.variables
        )

        data = serialize_output(data)

        return SimulationResponse(
            success=True,
            data=data,
        )

    except InvalidParameterError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )

    except InfeasibleExperimentError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )
    
    except Exception as e:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}",
        )