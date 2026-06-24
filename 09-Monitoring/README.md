# Module 09: Monitoring & Observability

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S13** | Exam area: **Domain 2 - Resilient (26%)** | Difficulty: ** | Study time: 3-4 hrs

## Overview
CloudWatch metrics/alarms/logs, CloudTrail, AWS Config and X-Ray - how you operate and recover systems.

**Exam weight signal:** Medium

## Key Services
- **CloudWatch** - Metrics, alarms, dashboards, Logs, Events.
- **CloudTrail** - Records API calls for audit/governance.
- **AWS Config** - Tracks resource configuration + compliance rules.
- **X-Ray** - Distributed tracing for microservices.
- **EventBridge** - React to operational events / schedules.

### Who answers what
| Question | Service |
|---|---|
| What is the CPU/latency? | CloudWatch |
| Who deleted the bucket? | CloudTrail |
| Is this resource compliant? | AWS Config |
| Why is this request slow? | X-Ray |

## Exam Decision Tree
```
Observability need?
+- Metrics, alarms, dashboards   -> CloudWatch
+- API audit (who did what)      -> CloudTrail
+- Config drift / compliance     -> AWS Config
+- Trace microservice latency    -> X-Ray
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Alarm when CPU > 80% | CloudWatch alarm -> SNS |
| Find who terminated an instance | CloudTrail event history |
| Detect a public S3 bucket created | AWS Config rule |
| Trace a slow API across services | X-Ray |
| Centralise OS logs | CloudWatch agent -> Logs |

## Key Points to Remember
- CloudWatch (what) vs CloudTrail (who) vs Config (how-configured).
- Alarms drive Auto Scaling and notifications.
- CloudTrail is on by default for 90 days of management events; trail to S3 for more.
- X-Ray is the microservices latency answer.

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
[<- Previous: Application Integration & Serverless](../08-Application-Integration/README.md)  |  [Main](../README.md)  |  [Next: Migration, Transfer & Hybrid ->](../10-Migration/README.md)
