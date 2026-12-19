from fastapi import APIRouter, HTTPException, status

from src.schemas.equipment import (
    EquipmentCreate,
    EquipmentResponse, EquipmentUpdate, EquipmentDeleteResponse
)

from src.repositories.equipment import (
    get_all_equipment,
    get_equipment_by_id,
    create_equipment, update_equipment, delete_equipment
)


router = APIRouter(
    prefix="/equipment",
    tags=["Equipment"]
)


@router.get("")
def read_equipment():
    return get_all_equipment()


@router.get("/{equipment_id}")
def read_equipment_by_id(equipment_id: int):
    equipment = get_equipment_by_id(equipment_id)

    if equipment is None:
        raise HTTPException(
            status_code=404,
            detail="Equipment not found"
        )

    return equipment


@router.post(
    "",
    response_model=EquipmentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_equipment(data: EquipmentCreate):
    equipment = create_equipment(data.model_dump())

    if equipment is None:
        raise HTTPException(
            status_code=409,
            detail="Inventory number already exists"
        )

    return equipment

@router.patch(
    "/{equipment_id}",
    response_model=EquipmentResponse,
    status_code=status.HTTP_200_OK
)
def patch_equipment(equipment_id: int, data: EquipmentUpdate):
    update_data = data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields to update"
        )

    equipment = update_equipment(equipment_id, update_data)

    if equipment is None:
        raise HTTPException(
            status_code=404,
            detail="Equipment not found"
        )

    return equipment

@router.delete(
    "/{equipment_id}",
    response_model=EquipmentDeleteResponse,
    status_code=status.HTTP_200_OK
)
def remove_equipment(equipment_id: int):
    equipment = delete_equipment(equipment_id)

    if equipment is None:
        raise HTTPException(
            status_code=404,
            detail="Equipment not found"
        )

    return EquipmentDeleteResponse