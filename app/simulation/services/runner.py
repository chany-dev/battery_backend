import pybamm

from app.simulation.exceptions import (
    InfeasibleExperimentError
)


def run_simulation(
    model,
    parameter_values,
    discharge_rate,
    cutoff_voltage,
):

    try:

        experiment = pybamm.Experiment([
            f"Discharge at {discharge_rate}C until {cutoff_voltage} V"
        ])
        
        sim = pybamm.Simulation(
            model,
            parameter_values=parameter_values,
            experiment=experiment,
        )
        
        solution = sim.solve()

        return solution

    except pybamm.SolverError as e:

        raise InfeasibleExperimentError(
            str(e)
        )