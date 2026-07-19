# 06: Networking (VPC, Route 53, CloudFront) - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
VPC design, subnets, route tables, IGW/NAT, SG vs NACL, endpoints, peering, Transit Gateway, plus Route 53 and CloudFront. The exam backbone.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Private S3 access, no internet | Gateway VPC Endpoint |
| Active-passive DR DNS | Route 53 Failover policy |
| Keep S3 origin private behind CDN | CloudFront + OAC |
| Many VPCs + on-prem hub | Transit Gateway |
| Block one IP at subnet level | NACL deny rule |
| Lowest latency to nearest Region | Route 53 Latency policy |

## Remember
- SG stateful vs NACL stateless is a guaranteed exam question.
- Gateway Endpoint (S3/DynamoDB, free) vs Interface Endpoint (PrivateLink, paid).
- Peering is non-transitive; Transit Gateway scales.
- CloudFront OAC = the modern way to keep S3 origins private.
