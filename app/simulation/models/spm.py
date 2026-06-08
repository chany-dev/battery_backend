from app.simulation.parameters.models_factory import get_spm_model


class SPMSimulator:

    def __init__(
        self,
        temperature: float,
        rn: float,
        rp: float,
    ):

        self.model, self.parameter_values = get_spm_model(
            temperature=temperature,
            rn=rn,
            rp=rp,
        )

    def get_model(self):

        return (
            self.model,
            self.parameter_values,
        )