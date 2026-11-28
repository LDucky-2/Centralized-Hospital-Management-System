from sqlmodel import SQLModel


class PathologyPlaceholderCreate(SQLModel):
    patient_id: str
    test_name: str
    billing_status: str = "UNPAID"
