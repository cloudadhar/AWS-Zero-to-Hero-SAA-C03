# 08: Application Integration & Serverless - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S10**.

## Goal
Build a decoupled, event-driven mini-pipeline.

## Steps
1. Create an SQS queue + DLQ; send and receive a test message.
2. Create an SNS topic; subscribe email + the SQS queue (fan-out).
3. Add an EventBridge schedule that triggers a Lambda every 5 min.
4. Wire S3 upload -> SNS -> SQS -> Lambda processing.
5. Force a failure and confirm the message lands in the DLQ.

## Cleanup (avoid charges)
Delete the queues, topic, rule, and Lambda.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
