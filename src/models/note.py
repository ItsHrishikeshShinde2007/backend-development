from pydantic import BaseModel

class NoteCreate(BaseModel):
    heading: str
    content: str

class NoteUpdate(BaseModel):
    heading: str
    content: str