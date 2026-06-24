# 08: Application Integration & Serverless - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S10**.

## Must-Know Bullets
- SQS = queue (1 consumer group, pull); SNS = pub/sub fan-out (push).
- SQS Standard = at-least-once, best-effort order; FIFO = exactly-once, ordered.
- SNS + SQS fan-out = classic decoupling pattern.
- EventBridge = event-driven routing incl. SaaS + schedules (cron).
- Kinesis Data Streams = real-time, ordered, replayable; Firehose = load to S3/Redshift.
- Step Functions orchestrate Lambda with retries/branching (Standard vs Express).
- DLQ (dead-letter queue) captures failed messages for later analysis.
- Spiky/async load -> queue it; broadcast -> SNS; stream -> Kinesis.

## SQS vs SNS vs EventBridge
| Service | Pattern |
|---|---|
| SQS | Point-to-point queue (pull) |
| SNS | Pub/sub fan-out (push) |
| EventBridge | Event routing + SaaS + schedule |

## One-Line Decision Guide
```
Integration need?
+- Decouple, buffer spiky load     -> SQS (+ DLQ)
+- Fan-out one message to many      -> SNS (+ SQS subscribers)
+- Route events / schedule / SaaS   -> EventBridge
+- Real-time ordered stream         -> Kinesis Data Streams
+- Orchestrate multi-step workflow  -> Step Functions
```
