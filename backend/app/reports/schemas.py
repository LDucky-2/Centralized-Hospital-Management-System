from sqlmodel import SQLModel


class ReportPlaceholderCreate(SQLModel):
    patient_id: str | None = None
