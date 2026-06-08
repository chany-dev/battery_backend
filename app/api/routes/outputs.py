from fastapi import APIRouter

from app.simulation.results.variables import (
    CORE_OUTPUTS,
    CONCENTRATION_OUTPUTS,
    ALL_OUTPUTS,
)

router = APIRouter(
    prefix="/outputs",
    tags=["Outputs"]
)


@router.get("/all")
def get_all_outputs():

    return {
        "outputs": ALL_OUTPUTS
    }


@router.get("/core")
def get_core_outputs():

    return {
        "outputs": CORE_OUTPUTS
    }


@router.get("/concentrations")
def get_concentration_outputs():

    return {
        "outputs": CONCENTRATION_OUTPUTS
    }