# 08: Application Integration & Serverless - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Decoupling with SQS, SNS, EventBridge, Kinesis, Step Functions and API Gateway - the resilience/serverless backbone.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Smooth a spiky workload | SQS queue between tiers |
| Notify 5 systems of one event | SNS fan-out |
| Run a job on a cron schedule | EventBridge Scheduler |
| Process clickstream in real time | Kinesis Data Streams |
| Coordinate a 6-step process | Step Functions |
| Capture failed messages | Dead-letter queue |

## Remember
- SQS decouples + buffers; SNS fans out; EventBridge routes events.
- FIFO when order/exactly-once matters (lower throughput).
- Kinesis for real-time streaming/replay; Firehose for delivery.
- Step Functions add retries/branching without custom glue code.
