from sqlmodel import SQLModel


class PrescriptionCreate(SQLModel):
    patient_id: str
