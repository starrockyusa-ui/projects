# Stories

## DOCPROC-101: Provision shared AWS resources
- Type: PLATFORM
- Description: Create shared VPC, IAM roles, S3 bucket, and EventBridge bus.
- Dependencies: none
- Definition of Done: Shared resources provisioned and accessible.

## DOCPROC-102: Define document metadata schema
- Type: DATA
- Description: Design and implement the document metadata schema.
- Dependencies: DOCPROC-101
- Definition of Done: Schema documented and migration plan created.

## DOCPROC-103: Build ingestion API
- Type: API
- Description: Build the API endpoint for document ingestion.
- Dependencies: DOCPROC-101
- Definition of Done: Endpoint exists and event emission contract is defined.

## DOCPROC-104: Build parsing service
- Type: DOMAIN
- Description: Implement parsing pipeline and metadata extraction.
- Dependencies: DOCPROC-102, DOCPROC-103
- Definition of Done: Parsing service processes documents and updates status.

## DOCPROC-105: Create upload dashboard
- Type: UI
- Description: Build a UI for document upload and status tracking.
- Dependencies: DOCPROC-103
- Definition of Done: UI screens function with backend API.

## DOCPROC-106: Validate parsing and UI flows
- Type: TEST
- Description: Create end-to-end and contract tests.
- Dependencies: DOCPROC-104, DOCPROC-105
- Definition of Done: Test suite passes for core flows.

## DOCPROC-107: Deploy and release pipeline
- Type: RELEASE
- Description: Configure CI/CD pipeline and release automation.
- Dependencies: DOCPROC-101, DOCPROC-102, DOCPROC-103, DOCPROC-104, DOCPROC-105, DOCPROC-106
- Definition of Done: Automated pipeline deploys artifacts to target environment.
