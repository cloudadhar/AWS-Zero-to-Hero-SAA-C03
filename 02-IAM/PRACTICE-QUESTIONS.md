# 02: Identity & Access Management - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

Test yourself with these 5 exam-style MCQs for this module.

---

### Question 1

An EC2 instance needs to read objects from an S3 bucket securely. The application should not store long-term credentials.

What is the BEST approach?

A. Store access keys inside the application code  
B. Attach an IAM role with required S3 permissions to the EC2 instance  
C. Use the AWS root user access keys  
D. Make the S3 bucket public  

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** IAM roles provide temporary credentials to AWS services like EC2. This is more secure than storing access keys.

</details>

---

### Question 2

A DevOps team needs read-only access to EC2 instances. They should not be able to start, stop, or terminate instances.

Which permission follows the principle of least privilege?

A. AdministratorAccess  
B. AmazonEC2FullAccess  
C. AmazonEC2ReadOnlyAccess  
D. Root user access  

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Least privilege means giving only the permissions required. Read-only access is enough if the team only needs to view EC2 resources.

</details>

---

### Question 3

You want to give 15 learners the same Amazon S3 read-only access. You also want to manage permissions easily in the future.

What should you do?

A. Attach the policy individually to each IAM user  
B. Create an IAM group, attach the S3 read-only policy, and add users to the group  
C. Share one IAM user with all learners  
D. Give all users AdministratorAccess  

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** IAM groups help manage permissions for multiple users together. This is cleaner and easier than attaching policies one by one.

</details>

---

### Question 4

A custom policy is created by your team and reused across multiple IAM users, groups, and roles.

Which type of policy is this?

A. Inline policy  
B. AWS managed policy  
C. Customer managed policy  
D. Root policy  

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Customer managed policies are created and managed by you. They can be reused across users, groups, and roles.

</details>

---

### Question 5

A company wants to allow a team lead to create IAM roles, but the team lead should never be able to grant permissions beyond a defined maximum limit.

Which IAM feature should be used?

A. IAM group  
B. Permission boundary  
C. MFA  
D. Access key rotation  

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** A permission boundary defines the maximum permissions an IAM user or role can receive. It is useful when delegating permission management safely.

</details>

---

**Score:** ___ / 5   -   Log it in `mock-tests/score-log.md`
