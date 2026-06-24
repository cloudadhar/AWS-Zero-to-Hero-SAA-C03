# 06: Networking (VPC, Route 53, CloudFront) - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S3, S8, S9**.

## Must-Know Bullets
- SG = stateful (return traffic auto-allowed); NACL = stateless (allow + deny, ordered rules).
- Public subnet = route to IGW; Private subnet = route to NAT for outbound only.
- Gateway Endpoint = S3 + DynamoDB (free); Interface Endpoint = PrivateLink (ENI, hourly).
- Peering is non-transitive; use Transit Gateway for many-VPC hub-and-spoke.
- Route 53 policies: Simple, Weighted, Latency, Failover, Geolocation, Geoproximity, Multivalue.
- CloudFront + OAC keeps S3 private; WAF/Shield protect the edge.
- Direct Connect = private, consistent bandwidth; VPN = encrypted over internet.
- One NAT per AZ for HA; NAT is charged per hour + per GB.

## SG vs NACL
|  | Security Group | NACL |
|---|---|---|
| Level | Instance/ENI | Subnet |
| State | Stateful | Stateless |
| Rules | Allow only | Allow + Deny (ordered) |

## One-Line Decision Guide
```
Networking question?
+- Private access to S3/DynamoDB        -> Gateway VPC Endpoint (free)
+- Private access to other AWS/SaaS     -> Interface Endpoint (PrivateLink)
+- Connect 2 VPCs                        -> VPC Peering
+- Connect many VPCs + on-prem          -> Transit Gateway
+- Consistent private bandwidth on-prem -> Direct Connect (+ VPN backup)
+- Block traffic at subnet edge          -> NACL (stateless)
```
