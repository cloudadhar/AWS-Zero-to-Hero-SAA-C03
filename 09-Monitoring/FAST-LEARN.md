# 09: Monitoring & Observability - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
CloudWatch metrics/alarms/logs, CloudTrail, AWS Config and X-Ray - how you operate and recover systems.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Alarm when CPU > 80% | CloudWatch alarm -> SNS |
| Find who terminated an instance | CloudTrail event history |
| Detect a public S3 bucket created | AWS Config rule |
| Trace a slow API across services | X-Ray |
| Centralise OS logs | CloudWatch agent -> Logs |

## Remember
- CloudWatch (what) vs CloudTrail (who) vs Config (how-configured).
- Alarms drive Auto Scaling and notifications.
- CloudTrail is on by default for 90 days of management events; trail to S3 for more.
- X-Ray is the microservices latency answer.
