# Payment Gateway Service

Core transaction processing engine for card payments, tokenization,
webhook delivery, and subscription billing.

## API Endpoints

- `POST /v1/payments` - Create a payment
- `POST /v1/refunds` - Create a refund
- `POST /v1/tokens` - Tokenize a card

## Running

```bash
docker build -t payment-gateway-service .
docker run -p 8001:8000 payment-gateway-service
```
