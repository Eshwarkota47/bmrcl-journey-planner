from fastapi import FastAPI
from pydantic import BaseModel
from planner.journey_planner import JourneyPlanner
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
planner = JourneyPlanner()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class JourneyRequest(BaseModel):
    source: str
    destination: str


@app.post("/plan-journey")
def plan_journey(request: JourneyRequest):
    try:
        result = planner.plan_journey(
            request.source,
            request.destination
        )
        return result
    except ValueError as e:
        return {"error": str(e)}
