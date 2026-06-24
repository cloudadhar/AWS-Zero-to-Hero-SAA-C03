# 12: Architecture Patterns - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
Min operational overhead for spiky, unpredictable web traffic. Best architecture?

A. EC2 + RDS
B. Serverless: API GW + Lambda + DynamoDB
C. On-prem
D. Single EC2

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Serverless scales automatically with near-zero ops for variable traffic.

</details>

---

### Question 2
Which adds resilience between a bursty web tier and workers?

A. Direct calls
B. SQS queue
C. Bigger instances
D. Single AZ

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** An SQS queue decouples tiers so bursts don't overwhelm workers.

</details>

---

### Question 3
Global users need low latency and regional failover. Which combo?

A. One Region + ALB
B. Route 53 + CloudFront + Aurora Global
C. NLB only
D. EFS

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Route 53 (latency/failover) + CloudFront + Aurora Global give global low latency + DR.

</details>

---

### Question 4
Where should session state live for a stateless, auto-scaled app tier?

A. On the instance disk
B. DynamoDB/ElastiCache
C. Instance store
D. Local memory

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Externalising sessions to DynamoDB/Redis keeps the tier stateless and scalable.

</details>

---

### Question 5
Best way to serve a static SPA plus a dynamic API cheaply?

A. EC2 for both
B. S3/CloudFront for static + API GW/Lambda for API
C. Two RDS
D. EKS

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Split static (S3/CloudFront) from dynamic (API GW + Lambda) for cost + scale.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
