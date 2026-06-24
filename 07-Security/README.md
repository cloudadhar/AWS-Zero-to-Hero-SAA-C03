# Module 07: Security & Encryption

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S2, S11** | Exam area: **Domain 1 - Secure (30%)** | Difficulty: *** | Study time: 5-7 hrs

## Overview
KMS & encryption, Secrets Manager, GuardDuty, Macie, Inspector, Security Hub, WAF & Shield. The highest-weighted exam domain.

**Exam weight signal:** Very High

## Key Services
- **KMS** - Managed encryption keys; integrates with most services.
- **Secrets Manager** - Store + auto-rotate secrets (vs SSM Parameter Store).
- **GuardDuty** - Threat detection from logs (no agents).
- **Macie** - Discovers sensitive data (PII) in S3.
- **Inspector** - Automated vulnerability scanning (EC2/ECR/Lambda).
- **Security Hub** - Aggregated security posture + standards.
- **WAF / Shield** - L7 web protection / DDoS protection.

### Secrets storage
| Service | Pick when |
|---|---|
| Secrets Manager | Auto-rotation, DB creds |
| SSM Parameter Store | Cheap config / SecureString |

### Detective services
| Service | Finds |
|---|---|
| GuardDuty | Threats from logs |
| Macie | Sensitive PII in S3 |
| Inspector | Software vulnerabilities |
| Security Hub | Aggregated posture |

## Exam Decision Tree
```
Security need?
+- Encrypt data at rest with audit       -> KMS (SSE-KMS)
+- Rotate DB credentials automatically    -> Secrets Manager
+- Detect compromised instances/keys      -> GuardDuty
+- Find PII in S3                         -> Macie
+- Scan for CVEs                          -> Inspector
+- Protect a web app at L7                -> WAF (+ Shield for DDoS)
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Auto-rotate RDS password | Secrets Manager |
| Detect crypto-mining on EC2 | GuardDuty |
| Discover credit-card data in S3 | Macie |
| Block SQL injection | AWS WAF |
| Central multi-account security view | Security Hub |
| FIPS 140-2 L3 dedicated keys | CloudHSM |

## Key Points to Remember
- Domain 1 is 30% - know KMS + the detective services cold.
- Secrets Manager rotates; Parameter Store is cheaper static config.
- GuardDuty/Macie/Inspector/Security Hub - know what each one finds.
- WAF = L7 rules; Shield Advanced = managed DDoS + cost protection.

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
[<- Previous: Networking (VPC, Route 53, CloudFront)](../06-Networking/README.md)  |  [Main](../README.md)  |  [Next: Application Integration & Serverless ->](../08-Application-Integration/README.md)
