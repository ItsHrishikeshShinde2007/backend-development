from pydantic import BaseModel

class Notecreate(BaseModel):
    heading: str
    content: str

class NoteUpdate(BaseModel):
    heading: str
    content: str