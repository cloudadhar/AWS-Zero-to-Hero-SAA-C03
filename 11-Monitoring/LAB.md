# Challenge 09: Observable and Auditable Workload

## Objective

Make a workload observable through metrics, logs, alarms, audit events, and configuration compliance.

## Use

- Amazon CloudWatch metrics, logs, alarms, and dashboards
- Amazon SNS notification
- AWS CloudTrail
- AWS Config
- CloudWatch Logs Insights
- AWS X-Ray or ServiceLens where appropriate

## Constraints

- Every alarm must represent an actionable condition.
- Evidence must distinguish operational telemetry from audit history.
- Configuration compliance must address a defined risk.
- Logs must not contain secrets or personal data.

## Proof of completion

- Dashboard showing meaningful workload signals
- Tested alarm and notification
- CloudTrail event interpretation
- Config compliance result
- Logs Insights query with a useful operational finding
- Monitoring versus auditing explanation

## Cleanup targets

Remove challenge-only alarms, dashboards, log groups, notification topics, Config resources, and traces that can continue generating cost.
