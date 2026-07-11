# Identity & Access Management - Practice Questions

> **DISCLAIMER:** These are original practice questions created for education and modelled on the AWS SAA-C03 exam style. They are **not** real exam questions and do not contain exam dumps.

---

# 02: Identity & Access Management - Practice Questions

Test yourself with these 5 exam-style MCQs for this module.

---

## Question 1

An EC2 instance needs to read objects from an S3 bucket securely. The application should not store long-term credentials.

What is the **BEST** approach?

A. Store access keys inside the application code  
B. Attach an IAM role with required S3 permissions to the EC2 instance  
C. Use the AWS root user access keys  
D. Make the S3 bucket public  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:** IAM roles provide temporary credentials to AWS services such as EC2. This is more secure than storing long-term access keys.

</details>

---

## Question 2

A DevOps team needs read-only access to EC2 instances. They should not be able to start, stop, or terminate instances.

Which permission follows the principle of least privilege?

A. AdministratorAccess  
B. AmazonEC2FullAccess  
C. AmazonEC2ReadOnlyAccess  
D. Root user access  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:** Least privilege means giving only the permissions required. Read-only access is sufficient when the team only needs to view EC2 resources.

</details>

---

## Question 3

You want to give 15 learners the same Amazon S3 read-only access. You also want to manage permissions easily in the future.

What should you do?

A. Attach the policy individually to each IAM user  
B. Create an IAM group, attach the S3 read-only policy, and add users to the group  
C. Share one IAM user with all learners  
D. Give all users AdministratorAccess  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:** IAM groups help manage permissions for multiple users together. This is cleaner and easier than attaching policies one by one.

</details>

---

## Question 4

A custom policy is created by your team and reused across multiple IAM users, groups, and roles.

Which type of policy is this?

A. Inline policy  
B. AWS managed policy  
C. Customer managed policy  
D. Root policy  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:** Customer managed policies are created and managed by you. They can be reused across users, groups, and roles.

</details>

---

## Question 5

A company wants to allow a team lead to create IAM roles, but the team lead should never be able to grant permissions beyond a defined maximum limit.

Which IAM feature should be used?

A. IAM group  
B. Permission boundary  
C. MFA  
D. Access key rotation  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:** A permission boundary defines the maximum permissions an IAM user or role can receive. It is useful when delegating permission management safely.

</details>

---

**Score:** ___ / 5  
Log it in: `mock-tests/score-log.md`

---

# 03: IAM Roles, STS & Temporary Credentials - Practice Questions

Test yourself with these 5 exam-style MCQs for this module.

---

## Question 1

An application running on an EC2 instance needs to download files from an S3 bucket. The application must not store permanent AWS access keys.

What is the **BEST** solution?

A. Configure an IAM user's access key using `aws configure`  
B. Attach an IAM role with the required S3 permissions to the EC2 instance  
C. Store the root user credentials in an environment variable  
D. Make all objects in the S3 bucket public  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:** An IAM role provides temporary credentials to the EC2 instance. The application can access S3 without storing long-term credentials.

</details>

---

## Question 2

An IAM role contains the following trust policy:

```json
{
  "Effect": "Allow",
  "Principal": {
    "Service": "ec2.amazonaws.com"
  },
  "Action": "sts:AssumeRole"
}
```

What does this policy define?

A. The S3 actions that the role can perform  
B. The users who can create the role  
C. The trusted entity that can assume the role  
D. The maximum permissions of the role  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:** A trust policy defines who or what is allowed to assume the role. In this example, the trusted principal is the EC2 service.

</details>

---

## Question 3

An EC2 instance has an IAM role that allows only:

- `s3:ListBucket`
- `s3:GetObject`

The instance successfully downloads a file but receives `AccessDenied` when attempting to upload a new file.

Why does the upload fail?

A. The trust policy does not allow EC2  
B. The EC2 instance does not have internet access  
C. The role does not include `s3:PutObject` permission  
D. STS credentials cannot be used with S3  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:** Uploading an object requires `s3:PutObject`. The role has only list and read permissions, so the upload is denied. This demonstrates least privilege.

</details>

---

## Question 4

What is the purpose of an instance profile in Amazon EC2?

A. It stores the EC2 operating system  
B. It passes an IAM role to an EC2 instance  
C. It creates permanent access keys for EC2  
D. It controls the EC2 instance type  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:** An instance profile is the container used to deliver an IAM role to an EC2 instance.

</details>

---

## Question 5

After attaching an IAM role to an EC2 instance, the following command returns an ARN containing:

```text
assumed-role/EC2-S3-ReadOnly-Role
```

What does this indicate?

A. The EC2 instance is using the AWS root user  
B. The EC2 instance is using an IAM user's permanent credentials  
C. The EC2 instance is using a temporary STS role session  
D. The S3 bucket is publicly accessible  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:** The `assumed-role` ARN shows that the EC2 instance is using temporary credentials issued for an IAM role session through AWS STS.

</details>

---

**Score:** ___ / 5  
Log it in: `mock-tests/score-log.md`

---

## Practical Challenge

Explain the following flow in your own words:

```text
EC2
  ↓
Instance Profile
  ↓
IAM Role
  ↓
AWS STS
  ↓
Temporary Credentials
  ↓
Amazon S3
```

Keep updating your progress in:

```text
mock-tests/score-log.md
```
