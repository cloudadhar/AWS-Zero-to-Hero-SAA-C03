# Module 10: Security & Encryption

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Operate and optimize** | Exam area: **Domain 1 - Secure (30%)** | Difficulty: *** | Study time: 5-7 hrs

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

## Learning Outcomes
- Design encryption at rest and in transit with appropriate key ownership and access controls.
- Select secure storage and rotation for credentials, secrets, and configuration values.
- Distinguish threat detection, sensitive-data discovery, vulnerability scanning, and posture management.
- Apply defense in depth across identity, network, application, data, logging, and recovery layers.

## Real-World Architecture Walkthrough
An internet application uses TLS, AWS WAF, private origins, and least-privilege roles. Data services encrypt with KMS keys whose policies are reviewed separately from IAM policies, and application credentials live in Secrets Manager. GuardDuty, Inspector, Macie, and Security Hub provide different security signals that flow into a documented investigation and response process.

## Official AWS Resources
- [AWS Key Management Service](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)
- [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-10---security)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Analytics & AI/ML](../09-Analytics/README.md)  |  [Main](../README.md)  |  [Next: Monitoring & Observability ->](../11-Monitoring/README.md)
