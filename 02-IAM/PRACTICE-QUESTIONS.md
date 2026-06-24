# 02: Identity & Access Management - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
An EC2 application must read from S3 securely. What is the BEST approach?

A. Store access keys in user data
B. Embed keys in the AMI
C. Attach an IAM role to the instance
D. Use the root user's keys

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Instance roles deliver auto-rotating temporary credentials - never hard-code keys.

</details>

---

### Question 2
A company must prevent ALL accounts in an OU from using a Region. What do they use?

A. IAM policy on each user
B. A Service Control Policy (SCP)
C. A permissions boundary
D. A resource policy

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** SCPs apply an org-wide guardrail (ceiling) to every principal in the targeted accounts/OUs.

</details>

---

### Question 3
Which statement about IAM policy evaluation is correct?

A. Allow overrides deny
B. Implicit allow by default
C. Explicit deny overrides any allow
D. SCPs grant permissions

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Order: explicit deny > explicit allow > implicit (default) deny. SCPs cap, never grant.

</details>

---

### Question 4
Corporate users in Active Directory need AWS console access without new IAM users. Best?

A. Share one IAM user
B. Federation via IAM Identity Center / SAML
C. Create keys for each user
D. Use the root account

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Federation maps existing corporate identities to AWS roles - no per-user IAM accounts.

</details>

---

### Question 5
What provides short-lived credentials for AssumeRole?

A. KMS
B. STS
C. Cognito
D. Secrets Manager

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** AWS STS (Security Token Service) issues temporary credentials when a role is assumed.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
