class SimulationError(Exception):
    pass


class InfeasibleExperimentError(SimulationError):
    pass


class InvalidParameterError(SimulationError):
    pass