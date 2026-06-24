# 12: Architecture Patterns - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S5, S8, capstone**.

## Goal
Build the serverless reference architecture end-to-end.

## Steps
1. Host a static page on S3 + CloudFront (OAC).
2. Create an API Gateway HTTP API -> Lambda.
3. Back the Lambda with a DynamoDB table (put/get).
4. Add Route 53 (or default domain) and test end-to-end.
5. Draw the architecture diagram and note the 6-Pillar mapping.

## Cleanup (avoid charges)
Delete API GW, Lambda, DynamoDB, CloudFront, and the bucket.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
