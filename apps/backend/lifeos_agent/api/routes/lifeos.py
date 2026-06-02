from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def get_lifeos() -> dict[str, object]:
    return {"sections": []}

