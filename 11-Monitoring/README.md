# Module 11: Monitoring & Observability

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Operate and optimize** | Exam area: **Domain 2 - Resilient (26%)** | Difficulty: ** | Study time: 3-4 hrs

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

## Learning Outcomes
- Separate metrics, logs, traces, API audit history, and configuration history.
- Build actionable alarms from workload symptoms rather than noisy infrastructure signals alone.
- Centralize operational evidence with appropriate retention and access controls.
- Use events and automation to detect, notify, and safely remediate known conditions.

## Real-World Architecture Walkthrough
A production workload publishes service and business metrics to CloudWatch, centralizes application logs, and traces distributed requests. CloudTrail records account activity, while AWS Config evaluates resource configuration and drift. Alarms notify responders or invoke tested automation, and dashboards connect technical health to customer impact.

## Official AWS Resources
- [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)
- [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-11---monitoring-and-observability)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Security & Encryption](../10-Security/README.md)  |  [Main](../README.md)  |  [Next: Cost Optimization & FinOps ->](../12-Cost-Optimization/README.md)
