from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, MISSING



class EquipmentCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    inventory_number: str = Field(
        min_length=1,
        max_length=50
    )

    name: str = Field(
        min_length=1,
        max_length=255
    )

    manufacturer: str | None = Field(
        default=None,
        max_length=100
    )

    model: str | None = Field(
        default=None,
        max_length=100
    )

    serial_number: str | None = Field(
        default=None,
        max_length=100
    )

    manufacture_year: int | None = Field(
        default=None,
        ge=1900,
        le=2100
    )

    is_active: bool = True

class EquipmentResponse(EquipmentCreate):
    id: int
    created_at: datetime

class EquipmentUpdate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    inventory_number: str | MISSING = Field(
        default=None, min_length=1, max_length=50
    )

    name: str | MISSING = Field(
        default=None, min_length=1, max_length=255
    )

    manufacturer: str | None = Field(
        default=None, max_length=100
    )

    model: str | None = Field(
        default=None, max_length=100
    )

    serial_number: str | None = Field(
        default=None, max_length=100
    )

    manufacture_year: int | None = Field(
        default=None, ge=1900, le=2100
    )

    is_active: bool | MISSING = MISSING

class EquipmentDeleteResponse(BaseModel):
    status: str = "success"