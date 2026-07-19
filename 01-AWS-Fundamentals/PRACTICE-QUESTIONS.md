# 01: AWS Fundamentals - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

Test yourself with these 5 exam-style MCQs for this module.

### Question 1
A company wants to improve availability of a web app in one Region. What is the FIRST step?

A. Use a larger EC2 instance

B. Deploy across multiple Availability Zones

C. Move to a different Region

D. Buy Reserved Instances

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** HA within a Region starts with spreading across >=2 AZs. Size and pricing don't add availability.

</details>

---

### Question 2
Under the Shared Responsibility Model, which is the CUSTOMER's responsibility?

A. Physical data centre security

B. Patching the EC2 guest OS

C. Hypervisor maintenance

D. Hardware disposal

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Customer handles security IN the cloud: guest OS, apps, data, IAM. AWS handles OF the cloud.

</details>

---

### Question 3
Which pillar focuses on using managed services and serverless to reduce impact?

A. Reliability

B. Cost Optimization

C. Sustainability

D. Security

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Sustainability (6th pillar) emphasises minimising environmental impact via efficient/managed services.

</details>

---

### Question 4
What is the SAA-C03 passing score?

A. 700/1000

B. 720/1000

C. 750/1000

D. 800/1000

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** SAA-C03: 65 questions, 130 minutes, pass mark 720/1000.

</details>

---

### Question 5
A learner wants to explore eligible AWS services while keeping spending visible. What should the learner review first?

A. Dedicated Hosts without a budget

B. AWS Free Tier

C. Reserved Instances for every experiment

D. An unrestricted administrator account

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Review current Free Tier eligibility and limits before creating resources, then use Budgets and billing alerts. Free Tier does not mean every AWS service is free.

</details>

---

**Score:** ___ / 5   -   Log it in `mock-tests/score-log.md`.
