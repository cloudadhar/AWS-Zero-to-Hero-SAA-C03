# Challenge 04: Secure and Lifecycle-Aware Object Storage

## Objective

Deliver private Amazon S3 content through CloudFront while demonstrating version recovery, encryption, and lifecycle management.

## Use

- Amazon S3
- S3 Block Public Access
- Versioning and lifecycle policies
- CloudFront with Origin Access Control
- AWS KMS encryption

## Constraints

- The S3 origin must not be public.
- New objects must be encrypted.
- A previous object version must be recoverable.
- Lifecycle choices must be justified by an access pattern.

## Proof of completion

- Working CloudFront delivery with a private origin
- Sanitized evidence of Block Public Access and encryption
- Version recovery result
- Lifecycle policy and cost rationale

## Cleanup targets

Remove the CloudFront distribution, test objects and versions, bucket, and challenge-only KMS resources when safe to do so.
