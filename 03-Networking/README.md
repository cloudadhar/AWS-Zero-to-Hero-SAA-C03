# Module 03: Networking (VPC, Route 53, CloudFront)

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Network and compute** | Exam area: **Domain 1/2/3/4** | Difficulty: *** | Study time: 8-10 hrs

## Overview
VPC design, subnets, route tables, IGW/NAT, SG vs NACL, endpoints, peering, Transit Gateway, plus Route 53 and CloudFront. The exam backbone.

**Exam weight signal:** Very High

## Key Services
- **VPC** - Isolated virtual network; CIDR, subnets, route tables.
- **IGW / NAT Gateway** - Internet for public subnets / outbound for private subnets.
- **Security Group / NACL** - Stateful instance firewall / stateless subnet firewall.
- **VPC Endpoints** - Private access without a NAT gateway; gateway endpoints serve S3/DynamoDB, while interface endpoints powered by AWS PrivateLink serve many AWS and endpoint services.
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
+- Private in-Region S3/DynamoDB access -> Gateway VPC Endpoint (no endpoint charge)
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
- Know the commonly tested distinction: security groups are stateful; network ACLs are stateless.
- S3/DynamoDB gateway endpoints have no additional endpoint charge; interface endpoints have hourly and data-processing charges. Verify current pricing.
- Peering is non-transitive; Transit Gateway scales.
- CloudFront OAC = the modern way to keep S3 origins private.

## Learning Outcomes
- Design public and private subnets across multiple Availability Zones.
- Trace traffic through route tables, gateways, security groups, and network ACLs.
- Choose among VPC endpoints, peering, Transit Gateway, VPN, and Direct Connect.
- Select Route 53 and edge services for availability, latency, and controlled failover.

## Real-World Architecture Walkthrough
Internet traffic resolves in Route 53 and reaches CloudFront before an Application Load Balancer in public subnets. Application instances run in private subnets across two or more Availability Zones, databases stay private, and gateway endpoints provide private S3 and DynamoDB access. NAT gateways are used only where private resources truly need outbound internet access.

## Official AWS Resources
- [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html)
- [Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html)
- [Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-03---networking)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Identity & Access Management](../02-IAM/README.md)  |  [Main](../README.md)  |  [Next: Compute (EC2, Lambda, Containers) ->](../04-Compute/README.md)
