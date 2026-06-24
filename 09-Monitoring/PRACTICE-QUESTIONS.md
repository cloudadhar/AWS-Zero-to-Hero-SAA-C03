# 09: Monitoring & Observability - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
Security asks WHO deleted an S3 bucket. Which service has the answer?

A. CloudWatch
B. CloudTrail
C. Config
D. X-Ray

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** CloudTrail records API calls including the principal, time and source.

</details>

---

### Question 2
You must alarm and auto-scale when CPU is high. Which service?

A. CloudTrail
B. CloudWatch
C. Config
D. Macie

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** CloudWatch metrics + alarms trigger Auto Scaling and notifications.

</details>

---

### Question 3
Detect when a resource drifts from a compliant configuration. Which?

A. AWS Config
B. CloudTrail
C. X-Ray
D. Inspector

<details><summary>Show Answer</summary>

**Answer: A**

**Explanation:** AWS Config tracks configuration state and evaluates compliance rules.

</details>

---

### Question 4
Find the slow microservice in a request chain. Which tool?

A. CloudWatch Logs
B. X-Ray
C. Config
D. CloudTrail

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** X-Ray provides distributed tracing to locate latency across services.

</details>

---

### Question 5
How do you get 1-minute EC2 metrics?

A. Basic monitoring
B. Detailed monitoring
C. CloudTrail
D. Config

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Detailed monitoring provides 1-minute granularity (standard is 5-minute).

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
