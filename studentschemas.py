from pydantic import BaseModel, ConfigDict

# Schema for creating a student
class StudentCreate(BaseModel):
    name: str
    email: str

# Schema for updating a student
class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None

# Schema for returning student details
class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    user_id: int | None = None

    model_config = ConfigDict(from_attributes=True)
