# Module 02: Identity & Access Management

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Foundation and identity** | Exam area: **Domain 1 - Secure (30%)** | Difficulty: ** | Study time: 4-5 hrs

## Overview
Users, groups, roles, policies, MFA, STS, identity federation, AWS Organizations and SCPs. The single most exam-heavy security topic.

**Exam weight signal:** High

## Key Services
- **IAM User** - Long-term identity for a person/app; avoid for workloads.
- **IAM Group** - Collection of users sharing permissions.
- **IAM Role** - Temporary credentials assumed by services/users/federated identities.
- **IAM Policy** - JSON document (Effect/Action/Resource/Condition) granting/denying access.
- **STS** - Issues short-lived credentials via AssumeRole.
- **AWS Organizations** - Multi-account management, OUs, consolidated billing.
- **Service Control Policy (SCP)** - Guardrail that sets the MAX permissions for accounts/OUs.
- **IAM Identity Center** - SSO + centralised permission sets (was AWS SSO).

### Users vs Roles
|  | IAM User | IAM Role |
|---|---|---|
| Credentials | Long-term keys/password | Temporary (STS) |
| Best for | Humans | Workloads, cross-account, federation |
| Rotation | Manual | Automatic |

### Policy types
| Type | Attached to | Purpose |
|---|---|---|
| Identity-based | User/Group/Role | What the principal can do |
| Resource-based | S3/SQS/KMS/etc. | Who can access the resource |
| SCP | Org/OU/Account | Max permission ceiling |
| Permissions boundary | User/Role | Max for that identity |

## Exam Decision Tree
```
Granting access?
+- App on EC2/Lambda needs AWS access -> IAM Role (instance/exec role), NO keys
+- Another AWS account needs access    -> Role + trust policy (cross-account)
+- Corporate users (AD/Okta)           -> Federation via IAM Identity Center / SAML
+- Restrict ALL accounts in an OU      -> Service Control Policy (SCP)
+- Mobile/web app users                -> Cognito identity pools
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| EC2 app needs S3 access | Attach an IAM role to the instance (no access keys) |
| Block a Region across all accounts | SCP at the OU/Org root |
| Give temp cross-account access | AssumeRole with a trust policy |
| Federate company logins | IAM Identity Center / SAML federation |
| Find publicly shared resources | IAM Access Analyzer |
| Audit who can do what | IAM Access Advisor + Credential Report |

## Key Points to Remember
- Roles, not keys - the #1 IAM exam reflex.
- SCPs restrict, never grant.
- Explicit deny always wins.
- Root user: MFA + lock away; create an admin IAM user instead.

## Learning Outcomes
- Read an IAM policy and identify its principal, actions, resources, and conditions.
- Choose roles and temporary credentials instead of long-lived workload keys.
- Distinguish identity policies, resource policies, permissions boundaries, and SCPs.
- Design centralized workforce access across multiple AWS accounts.

## Real-World Architecture Walkthrough
An organization separates production, development, security, and logging into different accounts. Workforce users sign in through IAM Identity Center, permission sets grant job-based access, and workloads assume roles for AWS API calls. SCPs provide organization guardrails while account roles still grant the permissions needed for each task.

## Official AWS Resources
- [IAM security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html)
- [AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-02---identity-and-access-management)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `PRACTICE-QUESTIONS.md` - exam-style questions + explanations
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: AWS Fundamentals](../01-AWS-Fundamentals/README.md)  |  [Main](../README.md)  |  [Next: Networking (VPC, Route 53, CloudFront) ->](../03-Networking/README.md)
