# 07: Security & Encryption - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
A team must auto-rotate database credentials every 30 days. Best service?

A. SSM Parameter Store
B. Secrets Manager
C. KMS
D. IAM

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Secrets Manager natively supports scheduled automatic rotation of secrets.

</details>

---

### Question 2
Which service detects sensitive PII stored in S3 buckets?

A. GuardDuty
B. Macie
C. Inspector
D. Config

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Macie uses ML to discover and classify sensitive data (PII) in S3.

</details>

---

### Question 3
You need threat detection across accounts with no agents to deploy. Which?

A. Inspector
B. GuardDuty
C. WAF
D. Shield

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** GuardDuty analyses CloudTrail/VPC/DNS logs for threats - agentless.

</details>

---

### Question 4
Which protects a web application from SQL injection and cross-site scripting?

A. Shield
B. WAF
C. GuardDuty
D. NACL

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** AWS WAF filters L7 traffic with managed rules for SQLi/XSS and rate limiting.

</details>

---

### Question 5
What encrypts the data key in envelope encryption?

A. The data itself
B. KMS customer master key
C. TLS
D. IAM policy

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** In envelope encryption, KMS encrypts the data key that encrypts your data.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
