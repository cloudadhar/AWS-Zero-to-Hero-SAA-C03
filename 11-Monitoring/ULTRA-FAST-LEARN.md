# 09: Monitoring & Observability - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S13**.

## Must-Know Bullets
- CloudWatch = what is happening (metrics/logs/alarms).
- CloudTrail = who did what (API audit trail).
- Config = how resources are configured + compliance over time.
- X-Ray = trace requests across microservices to find bottlenecks.
- Standard metrics 5-min; detailed monitoring = 1-min (extra cost).
- CloudWatch Logs needs the CloudWatch agent for OS/app logs.
- Alarms -> SNS -> action (e.g., Auto Scaling, notification).
- CloudTrail to S3 + Athena = query API history at scale.

## Who answers what
| Question | Service |
|---|---|
| What is the CPU/latency? | CloudWatch |
| Who deleted the bucket? | CloudTrail |
| Is this resource compliant? | AWS Config |
| Why is this request slow? | X-Ray |

## One-Line Decision Guide
```
Observability need?
+- Metrics, alarms, dashboards   -> CloudWatch
+- API audit (who did what)      -> CloudTrail
+- Config drift / compliance     -> AWS Config
+- Trace microservice latency    -> X-Ray
```
