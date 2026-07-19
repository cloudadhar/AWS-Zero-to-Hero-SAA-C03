# Challenge 08: Decoupled Event-Driven Pipeline

## Objective

Build an event-driven workflow that decouples producers and consumers, supports fanout, and isolates failed messages.

## Use

- Amazon SQS and a dead-letter queue
- Amazon SNS
- Amazon EventBridge
- AWS Lambda
- An event source such as Amazon S3
- CloudWatch logs and metrics

## Constraints

- Producers must not depend directly on consumer availability.
- Retry and dead-letter behaviour must be defined.
- Duplicate or failed delivery must be considered.
- Permissions must be scoped to the required event path.

## Proof of completion

- Architecture and event-flow diagram
- Successful fanout or routed-event evidence
- Deliberate failure reaching the dead-letter queue
- Retry, idempotency, and observability explanation
- SQS versus SNS versus EventBridge decision summary

## Cleanup targets

Remove queues, topics, event rules, functions, logs, and event-source resources created only for the challenge.
