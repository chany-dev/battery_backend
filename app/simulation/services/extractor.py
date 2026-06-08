from app.simulation.exceptions import (
    InfeasibleExperimentError
)
from app.simulation.results.variables import (
    OUTPUT_VARIABLES
)
def extract_solution(solution, requested_variables):

    if solution.__class__.__name__ == "EmptySolution":
        raise InfeasibleExperimentError(
            "Simulation returned an empty solution."
        )
    available_outputs = {
    variable:
        solution[
            OUTPUT_VARIABLES[variable]
        ].entries.tolist()

    for variable in requested_variables
}

    return available_outputs