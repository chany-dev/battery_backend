from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.simulate import (
    router as simulate_router
)
from app.api.routes.outputs import (
    router as outputs_router
)

app = FastAPI(
    title="Battery Simulator"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://chany-dev.github.io"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    simulate_router
)
app.include_router(
    outputs_router,
)
