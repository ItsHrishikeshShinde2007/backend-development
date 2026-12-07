from fastapi import APIRouter

router = APIRouter(
    tags=["General"]
)

@router.get("/hello")
def hello():
    return {"message": "Hello there! Welcome to the backend."}
