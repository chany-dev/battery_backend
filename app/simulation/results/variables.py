OUTPUT_VARIABLES = {
    "Time [s]":
        "Time [s]",

    "Terminal voltage [V]":
        "Terminal voltage [V]",

    "Current [A]":
        "Current [A]",

    "X-averaged negative particle concentration [mol.m-3]":
        "X-averaged negative particle concentration [mol.m-3]",

    "X-averaged positive particle concentration [mol.m-3]":
        "X-averaged positive particle concentration [mol.m-3]",
}


CORE_OUTPUTS = [
    OUTPUT_VARIABLES["Time [s]"],
    OUTPUT_VARIABLES["Terminal voltage [V]"],
    OUTPUT_VARIABLES["Current [A]"],
]


CONCENTRATION_OUTPUTS = [
    OUTPUT_VARIABLES[
        "X-averaged negative particle concentration [mol.m-3]"
    ],
    OUTPUT_VARIABLES[
        "X-averaged positive particle concentration [mol.m-3]"
    ],
]


ALL_OUTPUTS = list(
    OUTPUT_VARIABLES.values()
)