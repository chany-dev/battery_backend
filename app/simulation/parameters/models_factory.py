import pybamm


def get_spm_model(
    temperature,
    rn,
    rp,
):

    model = pybamm.lithium_ion.SPM()

    parameter_values = pybamm.ParameterValues(
        "Chen2020"
    )

    parameter_values.update(
        {
            "Ambient temperature [K]":
                temperature + 273.15,

            "Negative particle radius [m]":
                rn,

            "Positive particle radius [m]":
                rp,
        }
    )

    return model, parameter_values