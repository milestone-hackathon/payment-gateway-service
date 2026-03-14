from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.processor import process_payment
from app.core.idempotency import check_idempotency, store_idempotency

router = APIRouter()

class PaymentRequest(BaseModel):
    amount: int
    currency: str
    payment_method: str
    idempotency_key: str | None = None
    metadata: dict | None = None

@router.post("/payments")
async def create_payment(req: PaymentRequest):
    # Check idempotency
    if req.idempotency_key:
        existing = await check_idempotency(req.idempotency_key)
        if existing:
            return existing

    result = await process_payment(
        amount=req.amount,
        currency=req.currency,
        payment_method=req.payment_method,
    )

    if req.idempotency_key:
        await store_idempotency(req.idempotency_key, result)

    return result
