# 05: Databases (RDS, Aurora, DynamoDB) - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S7**.

## Goal
Demonstrate RDS Multi-AZ failover and a DynamoDB table.

## Steps
1. Launch an RDS MySQL with Multi-AZ enabled.
2. Trigger 'Reboot with failover' and watch the AZ switch.
3. Add a Read Replica and run a read query against it.
4. Create a DynamoDB table (on-demand) and put/get an item.
5. Enable DynamoDB Streams and note the event payload.

## Cleanup (avoid charges)
Delete the RDS instance + replica and the DynamoDB table.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
