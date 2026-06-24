# Module 06: Networking (VPC, Route 53, CloudFront)

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S3, S8, S9** | Exam area: **Domain 1/3** | Difficulty: *** | Study time: 8-10 hrs

## Overview
VPC design, subnets, route tables, IGW/NAT, SG vs NACL, endpoints, peering, Transit Gateway, plus Route 53 and CloudFront. The exam backbone.

**Exam weight signal:** Very High

## Key Services
- **VPC** - Isolated virtual network; CIDR, subnets, route tables.
- **IGW / NAT Gateway** - Internet for public subnets / outbound for private subnets.
- **Security Group / NACL** - Stateful instance firewall / stateless subnet firewall.
- **VPC Endpoints** - Private access to AWS services (Gateway for S3/DynamoDB, Interface for the rest).
- **Peering / Transit Gateway** - Connect VPCs (1:1) / hub-and-spoke at scale.
- **Route 53** - DNS with routing policies + health checks.
- **CloudFront** - CDN with edge caching, OAC, WAF, Shield.

### SG vs NACL
|  | Security Group | NACL |
|---|---|---|
| Level | Instance/ENI | Subnet |
| State | Stateful | Stateless |
| Rules | Allow only | Allow + Deny (ordered) |

### Route 53 policies
| Policy | Use |
|---|---|
| Failover | Active-passive DR |
| Latency | Lowest-latency Region |
| Weighted | A/B or gradual shift |
| Geolocation | Route by user location |
| Multivalue | Return multiple healthy IPs |

## Exam Decision Tree
```
Networking question?
+- Private access to S3/DynamoDB        -> Gateway VPC Endpoint (free)
+- Private access to other AWS/SaaS     -> Interface Endpoint (PrivateLink)
+- Connect 2 VPCs                        -> VPC Peering
+- Connect many VPCs + on-prem          -> Transit Gateway
+- Consistent private bandwidth on-prem -> Direct Connect (+ VPN backup)
+- Block traffic at subnet edge          -> NACL (stateless)
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Private S3 access, no internet | Gateway VPC Endpoint |
| Active-passive DR DNS | Route 53 Failover policy |
| Keep S3 origin private behind CDN | CloudFront + OAC |
| Many VPCs + on-prem hub | Transit Gateway |
| Block one IP at subnet level | NACL deny rule |
| Lowest latency to nearest Region | Route 53 Latency policy |

## Key Points to Remember
- SG stateful vs NACL stateless is a guaranteed exam question.
- Gateway Endpoint (S3/DynamoDB, free) vs Interface Endpoint (PrivateLink, paid).
- Peering is non-transitive; Transit Gateway scales.
- CloudFront OAC = the modern way to keep S3 origins private.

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
[<- Previous: Databases (RDS, Aurora, DynamoDB)](../05-Database/README.md)  |  [Main](../README.md)  |  [Next: Security & Encryption ->](../07-Security/README.md)
