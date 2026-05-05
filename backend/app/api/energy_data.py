from fastapi import APIRouter
from ..models.energy_data import EnergyConsumption

router = APIRouter()

@router.get("/energy", response_model=list[EnergyConsumption])
async def get_energy_data():
    return []
