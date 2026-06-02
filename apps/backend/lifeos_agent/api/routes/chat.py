from fastapi import APIRouter

router = APIRouter()


@router.post("")
async def chat() -> dict[str, str]:
    return {"message": "chat endpoint placeholder"}

