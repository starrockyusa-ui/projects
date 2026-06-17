# Dependency Graph

## Nodes
- `DOCPROC-100` Epic
- `DOCPROC-101` PLATFORM: Provision shared AWS resources
- `DOCPROC-102` DATA: Define document metadata schema
- `DOCPROC-103` SERVICE: Build ingestion API
- `DOCPROC-104` DOMAIN: Build parsing service
- `DOCPROC-105` UI: Create upload dashboard
- `DOCPROC-106` TEST: Validate parsing and UI flows
- `DOCPROC-107` RELEASE: Deploy and release pipeline

## Dependencies
- `DOCPROC-102` depends on `DOCPROC-101`
- `DOCPROC-103` depends on `DOCPROC-101`
- `DOCPROC-104` depends on `DOCPROC-102` and `DOCPROC-103`
- `DOCPROC-105` depends on `DOCPROC-103`
- `DOCPROC-106` depends on `DOCPROC-104` and `DOCPROC-105`
- `DOCPROC-107` depends on all prior stories

## Execution Order
1. PLATFORM
2. DATA
3. SERVICE
4. DOMAIN
5. UI
6. TEST
7. RELEASE
