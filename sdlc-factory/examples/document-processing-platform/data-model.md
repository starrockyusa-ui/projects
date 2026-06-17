# Data Model

## DocumentMetadata
- documentId: UUID
- filename: string
- uploadedAt: timestamp
- status: string
- parsedAt: timestamp
- metadata: JSON

## Relations
- DocumentMetadata references user and ingestion source.

## Indexes
- documentId (primary key)
- uploadedAt (GSI/secondary index)
- status (query index)

## Migration Strategy
- Create initial DocumentMetadata table.
- Add metadata JSON schema validation.
- Backfill existing ingestion records if present.
