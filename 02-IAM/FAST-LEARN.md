# 02: Identity & Access Management - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Users, groups, roles, policies, MFA, STS, identity federation, AWS Organizations and SCPs. The single most exam-heavy security topic.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| EC2 app needs S3 access | Attach an IAM role to the instance (no access keys) |
| Block a Region across all accounts | SCP at the OU/Org root |
| Give temp cross-account access | AssumeRole with a trust policy |
| Federate company logins | IAM Identity Center / SAML federation |
| Find publicly shared resources | IAM Access Analyzer |
| Audit who can do what | IAM Access Advisor + Credential Report |

## Remember
- Roles, not keys - the #1 IAM exam reflex.
- SCPs restrict, never grant.
- Explicit deny always wins.
- Root user: MFA + lock away; create an admin IAM user instead.
