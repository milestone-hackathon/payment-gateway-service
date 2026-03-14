from fastapi import FastAPI

app = FastAPI(title="Payment Gateway Service", version="1.0.0")

from app.api import routes_payments, routes_refunds, routes_tokens
app.include_router(routes_payments.router, prefix="/v1")
app.include_router(routes_refunds.router, prefix="/v1")
app.include_router(routes_tokens.router, prefix="/v1")

@app.get("/health")
async def health():
    return {"status": "ok"}
