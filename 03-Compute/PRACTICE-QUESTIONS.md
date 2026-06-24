# 03: Compute (EC2, Lambda, Containers) - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
A batch job tolerates interruption and must be cheapest. Which pricing model?

A. On-Demand
B. Reserved
C. Spot
D. Dedicated

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Spot is up to 90% cheaper and ideal for fault-tolerant, flexible workloads (2-min warning).

</details>

---

### Question 2
An app needs content-based routing to microservices over HTTPS. Which LB?

A. NLB
B. ALB
C. GWLB
D. CLB

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** ALB operates at L7 and supports path/host routing - perfect for microservices.

</details>

---

### Question 3
A function must run for 25 minutes. What should you use instead of Lambda?

A. Increase Lambda timeout
B. Use Fargate/ECS or Step Functions
C. Use a larger memory size
D. Use provisioned concurrency

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Lambda max is 15 min. Long-running work belongs on Fargate/ECS, AWS Batch, or Step Functions.

</details>

---

### Question 4
Which storage is LOST when an EC2 instance stops?

A. EBS volume
B. Instance store
C. EFS
D. S3

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Instance store is ephemeral - data is lost on stop/terminate. EBS persists.

</details>

---

### Question 5
Predictable traffic spike every Monday 9 AM. MOST cost-effective scaling?

A. Target tracking
B. Simple scaling
C. Scheduled scaling
D. Manual

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Scheduled scaling pre-provisions capacity for known, time-based patterns.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
