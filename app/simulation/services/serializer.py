from typing import Dict, Any


class SimulationSerializer:
    """
    Formats simulation output for API responses.
    """

    def serialize(
        self,
        simulation_output: Dict[str, Any]
    ) -> Dict[str, Any]:

        if simulation_output is None:
            return {}

        return simulation_output


def serialize_output(
    simulation_output: dict
) -> dict:

    return SimulationSerializer().serialize(
        simulation_output
    )