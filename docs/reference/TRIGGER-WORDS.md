# Trigger-Word Cheat Sheet

| If the question says... | Lean toward... |
|---|---|
| cheapest / minimize cost | Spot, Savings Plans, S3 lifecycle, single NAT, serverless |
| highly available / fault tolerant | Multi-AZ, Auto Scaling, ELB, Route 53 failover |
| disaster recovery / multi-region | Cross-region replication, pilot light / warm standby |
| decouple / async / spiky load | SQS, SNS, EventBridge |
| least operational overhead / managed | Lambda, Fargate, DynamoDB, Aurora Serverless |
| secure / encrypt / least privilege | IAM roles (not keys), KMS, private subnets, endpoints |
| real-time streaming | Kinesis |
| huge one-time transfer | Snowball; ongoing -> Direct Connect / DataSync |
| can't modify the app / lift-and-shift | EC2 + EBS/EFS |
