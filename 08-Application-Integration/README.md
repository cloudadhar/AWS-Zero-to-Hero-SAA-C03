# Module 08: Application Integration & Serverless

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Delivery and integration** | Exam area: **Domain 2 - Resilient (26%)** | Difficulty: ** | Study time: 4-6 hrs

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
| Amazon Data Firehose | Managed delivery of streaming data to S3, Redshift, OpenSearch Service, and other destinations |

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
- Use FIFO when ordering and deduplication matter; consumers must still be idempotent for end-to-end correctness.
- Kinesis Data Streams for real-time streaming and replay; Amazon Data Firehose for managed delivery.
- Step Functions add retries/branching without custom glue code.

## Learning Outcomes
- Select queues, topics, event buses, and streams from delivery and consumption needs.
- Design idempotent consumers with retries, visibility timeouts, and dead-letter queues.
- Use Step Functions for multi-step orchestration, branching, and controlled failure handling.
- Combine API Gateway and Lambda without tightly coupling synchronous and asynchronous work.

## Real-World Architecture Walkthrough
An order API validates a request, stores the order, and publishes an event. SQS buffers independent worker tasks, SNS fans notifications to multiple subscribers, and EventBridge routes business events to interested systems. Step Functions coordinates payment and fulfillment with explicit retries and compensating paths, while dead-letter queues isolate messages that need investigation.

## Official AWS Resources
- [Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)
- [Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html)
- [AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-08---application-integration-and-serverless)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Migration, Transfer & Hybrid](../07-Migration/README.md)  |  [Main](../README.md)  |  [Next: Analytics & AI/ML ->](../09-Analytics/README.md)
