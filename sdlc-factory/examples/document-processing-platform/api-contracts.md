# API Contracts

## Ingestion API
- Path: `POST /documents/ingest`
- Request: `file`, `metadata`
- Response: `ingestionId`, `status`
- Auth: bearer token
- Event: `DocumentIngested`

## Document Status API
- Path: `GET /documents/{id}/status`
- Response: `status`, `processingState`, `errors`
- Auth: bearer token

## Review API
- Path: `GET /documents/review`
- Response: list of documents needing review
- Auth: bearer token
