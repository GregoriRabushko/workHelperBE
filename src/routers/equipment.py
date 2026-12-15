from fastapi import APIRouter, HTTPException
from src.repositories.equipment import get_all_equipment, get_equipment_by_id

router = APIRouter(
    prefix="/equipment",
    tags=["equipment"]
)

@router.get("")
def read_equipment():
    return get_all_equipment()

@router.get("/{id}")
def read_equipment_by_id(id: int):
    equipment = get_equipment_by_id(id)

    if equipment is None:
        raise HTTPException(
            status_code=404,
            detail="Equipment not found"
        )

    return equipment