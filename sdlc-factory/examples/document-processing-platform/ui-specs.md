# UI Specs

## Upload Dashboard
- Screen: Document Upload
- Components: file selector, metadata form, upload progress
- States: idle, uploading, success, error
- API dependencies: `POST /documents/ingest`

## Processing Status
- Screen: Document Status
- Components: status list, retry button, error details
- States: pending, processing, complete, failed
- API dependencies: `GET /documents/{id}/status`

## Review Interface
- Screen: Document Review
- Components: document preview, feedback form, approve/reject buttons
- API dependencies: `GET /documents/review`
