# 04: Storage (S3, EBS, EFS, FSx) - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
Logs must be archived cheaply and retrieved within 12 hours. Best class?

A. S3 Standard
B. S3 Standard-IA
C. S3 Glacier Deep Archive
D. S3 One Zone-IA

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Deep Archive is the cheapest; standard retrieval within ~12 hours fits the requirement.

</details>

---

### Question 2
A Linux fleet across AZs needs a shared file system. Which service?

A. EBS
B. EFS
C. FSx for Windows
D. S3

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** EFS is a managed, multi-AZ NFS file system for Linux workloads.

</details>

---

### Question 3
Access patterns are unknown and you want no retrieval fees. Which S3 class?

A. Standard-IA
B. One Zone-IA
C. Intelligent-Tiering
D. Glacier

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Intelligent-Tiering auto-tiers objects with no retrieval fees - ideal for unknown patterns.

</details>

---

### Question 4
How do you guarantee records cannot be deleted or overwritten (WORM)?

A. Bucket policy
B. S3 Object Lock + Versioning
C. MFA Delete only
D. Glacier

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Object Lock enforces WORM; Versioning underpins it.

</details>

---

### Question 5
Which EBS volume gives a 3000 IOPS baseline at lowest cost?

A. io2
B. gp3
C. st1
D. sc1

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** gp3 provides 3000 IOPS baseline independent of size, at lower cost than provisioned IOPS.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
