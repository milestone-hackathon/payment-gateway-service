from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class TokenRequest(BaseModel):
    card_number: str
    exp_month: int
    exp_year: int
    cvc: str

@router.post("/tokens")
async def create_token(req: TokenRequest):
    return {"id": "tok_abc123", "type": "card", "last4": req.card_number[-4:]}
