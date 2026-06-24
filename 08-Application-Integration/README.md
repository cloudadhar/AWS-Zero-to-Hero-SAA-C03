# Module 08: Application Integration & Serverless

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S10** | Exam area: **Domain 2 - Resilient (26%)** | Difficulty: ** | Study time: 4-6 hrs

## Overview
Decoupling with SQS, SNS, EventBridge, Kinesis, Step Functions and API Gateway - the resilience/serverless backbone.

**Exam weight signal:** High

## Key Services
- **SQS** - Managed message queue; decouple producers/consumers.
- **SNS** - Pub/sub fan-out to many subscribers.
- **EventBridge** - Event bus + rules; SaaS & scheduled events.
- **Kinesis** - Real-time streaming (Data Streams/Firehose).
- **Step Functions** - Serverless workflow orchestration.
- **API Gateway** - Managed REST/HTTP/WebSocket APIs.

### SQS vs SNS vs EventBridge
| Service | Pattern |
|---|---|
| SQS | Point-to-point queue (pull) |
| SNS | Pub/sub fan-out (push) |
| EventBridge | Event routing + SaaS + schedule |

### Streaming
| Service | Use |
|---|---|
| Kinesis Data Streams | Real-time, replayable |
| Kinesis Firehose | Near-real-time load to S3/Redshift |

## Exam Decision Tree
```
Integration need?
+- Decouple, buffer spiky load     -> SQS (+ DLQ)
+- Fan-out one message to many      -> SNS (+ SQS subscribers)
+- Route events / schedule / SaaS   -> EventBridge
+- Real-time ordered stream         -> Kinesis Data Streams
+- Orchestrate multi-step workflow  -> Step Functions
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Smooth a spiky workload | SQS queue between tiers |
| Notify 5 systems of one event | SNS fan-out |
| Run a job on a cron schedule | EventBridge Scheduler |
| Process clickstream in real time | Kinesis Data Streams |
| Coordinate a 6-step process | Step Functions |
| Capture failed messages | Dead-letter queue |

## Key Points to Remember
- SQS decouples + buffers; SNS fans out; EventBridge routes events.
- FIFO when order/exactly-once matters (lower throughput).
- Kinesis for real-time streaming/replay; Firehose for delivery.
- Step Functions add retries/branching without custom glue code.

## CloudAdhar 6-Pillar Lens
In class we map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it live (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `ULTRA-FAST-LEARN.md` - 15-minute cram bullets
- `FAST-LEARN.md` - 45-minute condensed essentials
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `PRACTICE-QUESTIONS.md` - exam-style questions + explanations
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Security & Encryption](../07-Security/README.md)  |  [Main](../README.md)  |  [Next: Monitoring & Observability ->](../09-Monitoring/README.md)
