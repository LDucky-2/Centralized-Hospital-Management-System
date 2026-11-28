from typing import Any
from sqlmodel import SQLModel


class BillCreate(SQLModel):
    patient_id: str
    line_items: list[dict[str, Any]]


class BillUpdate(SQLModel):
    line_items: list[dict[str, Any]]
