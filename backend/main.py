from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.database import (
    initialize_database,
    get_price_list_from_db,
    add_service_to_db,
    delete_service_from_db,
)

from backend.estimator_logic import get_rate, calculate_total_price

app = FastAPI(title="Construction Estimator API")

# Allow the frontend to talk to the backend smoothly
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Initialize database on startup
@app.on_event("startup")
def startup_event():
    initialize_database()


# Define what data structure the frontend must send us (Pydantic validation)
class EstimateRequest(BaseModel):
    project_type: str
    sq_ft: float


@app.get("/services")
def get_services():
    """Endpoint for frontend to dynamically load dropdown options."""
    price_list = get_price_list_from_db()
    return {"services": list(price_list.keys())}


@app.post("/calculate")
def calculate_estimate(data: EstimateRequest):
    """Endpoint that runs your business logic and returns the total price."""
    price_list = get_price_list_from_db()

    try:
        if data.sq_ft <= 0:
            raise ValueError("Surface area must be greater than zero.")

        rate = get_rate(data.project_type, price_list)
        if not rate:
            raise HTTPException(status_code=400, detail="Unknown project type.")

        total_price = calculate_total_price(rate, data.project_type, data.sq_ft)
        return {"project_type": data.project_type, "sq_ft": data.sq_ft, "total_price": round(total_price, 2)}

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))



class ServiceCreateRequest(BaseModel):
    project_type: str
    rate: float


@app.post("/services")
def add_service(data: ServiceCreateRequest):
    """Add or update a service rate."""
    add_service_to_db(data.project_type.lower(), data.rate)
    return {"message": f"Service '{data.project_type}' added successfully."}

@app.delete("/services/{project_type}")
def delete_service(project_type: str):
    """Delete a service from the validation database."""
    delete_service_from_db(project_type.lower())
    return {"message": f"Service '{project_type}' deleted successfully."}