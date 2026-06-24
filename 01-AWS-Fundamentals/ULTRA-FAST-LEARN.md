# 01: AWS Fundamentals - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S1**.

## Must-Know Bullets
- 6 Pillars: Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability.
- Region = geographic area; AZ = isolated data centre(s); always design for >=2 AZs.
- Edge Locations serve CloudFront + global services (not full compute).
- Shared Responsibility: AWS = security OF the cloud; You = security IN the cloud.
- IaaS (EC2) vs PaaS (Beanstalk) vs SaaS (managed apps).
- Exam: 65 Q - 130 min - pass 720/1000 - $150 - 3 yrs - Pearson VUE.
- Domains: Secure 30% - Resilient 26% - High-Performing 24% - Cost 20%.
- Free Tier: 750 hrs t2/t3.micro, 5 GB S3, always-free Lambda 1M req.

## Cloud models
| Model | You manage | AWS example |
|---|---|---|
| IaaS | OS, app, data | EC2, VPC, EBS |
| PaaS | App, data | Elastic Beanstalk, RDS |
| SaaS | Just use it | WorkMail, Chime |

## One-Line Decision Guide
```
Where does this exam question live?
+- Mentions IAM/KMS/encryption/least-privilege -> Domain 1 Secure (30%)
+- Mentions Multi-AZ/DR/backup/decouple        -> Domain 2 Resilient (26%)
+- Mentions latency/throughput/scaling/cache   -> Domain 3 Performance (24%)
+- Mentions cheapest/right-size/lifecycle      -> Domain 4 Cost (20%)
```
