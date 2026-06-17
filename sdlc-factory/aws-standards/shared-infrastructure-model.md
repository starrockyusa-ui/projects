# Shared Infrastructure Model

## Purpose
Define shared AWS resources that must be reused across stories and features.

## Shared Resources
- VPC
- IAM roles and policies
- Shared S3 bucket(s)
- Shared RDS/DynamoDB clusters
- Central EventBridge bus
- Shared logging and monitoring

## Rules
- Shared resources are defined once and never recreated per story.
- Each story may request logical access to shared resources.
- Resource ownership and reuse must be explicit.
