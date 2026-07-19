# 07: Security & Encryption - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S2, S11**.

## Must-Know Bullets
- Encryption at rest = KMS (SSE-KMS); in transit = TLS.
- Secrets Manager auto-rotates; Parameter Store is cheaper for plain config.
- GuardDuty = threat detection; Macie = S3 PII; Inspector = vuln scanning.
- Security Hub = aggregator/dashboard across accounts.
- WAF = L7 (SQLi/XSS, rate-limit); Shield Advanced = managed DDoS.
- KMS key policies + grants control who uses keys; CloudTrail logs key use.
- Envelope encryption: data key encrypts data; KMS encrypts the data key.
- CloudHSM = dedicated, single-tenant hardware (FIPS 140-2 Level 3).

## Secrets storage
| Service | Pick when |
|---|---|
| Secrets Manager | Auto-rotation, DB creds |
| SSM Parameter Store | Cheap config / SecureString |

## One-Line Decision Guide
```
Security need?
+- Encrypt data at rest with audit       -> KMS (SSE-KMS)
+- Rotate DB credentials automatically    -> Secrets Manager
+- Detect compromised instances/keys      -> GuardDuty
+- Find PII in S3                         -> Macie
+- Scan for CVEs                          -> Inspector
+- Protect a web app at L7                -> WAF (+ Shield for DDoS)
```
