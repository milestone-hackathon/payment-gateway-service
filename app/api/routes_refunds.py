from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class RefundRequest(BaseModel):
    payment_id: str
    amount: int | None = None
    reason: str | None = None

@router.post("/refunds")
async def create_refund(req: RefundRequest):
    return {"id": "ref_123", "status": "succeeded", "amount": req.amount}
