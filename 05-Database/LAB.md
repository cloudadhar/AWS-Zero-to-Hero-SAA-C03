# Challenge 05: Resilient Relational and NoSQL Data

## Objective

Demonstrate relational database failover and model a small workload in DynamoDB using an access-pattern-first design.

## Use

- Amazon RDS or Amazon Aurora with Multi-AZ capability
- Read scaling where appropriate
- Backups or snapshots
- Amazon DynamoDB
- Partition and sort keys
- DynamoDB Streams or TTL

## Constraints

- Database access must remain private and least-privileged.
- The DynamoDB key design must be driven by documented access patterns.
- Failover or recovery behaviour must be tested and measured.
- Avoid retaining billable database capacity after validation.

## Proof of completion

- Failover or recovery evidence and observations
- Relational read-scaling decision
- DynamoDB access-pattern table and key design
- Successful item operations and Streams or TTL evidence
- One availability/cost trade-off

## Cleanup targets

Remove relational databases, replicas, snapshots not required for evidence, DynamoDB tables, and cache resources created for the challenge.
