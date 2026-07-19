# Challenge 03: Self-Healing Web Tier

## Objective

Build a load-balanced web tier that remains available when an instance fails and adjusts capacity with demand.

## Use

- EC2 launch template
- EC2 Auto Scaling group across two Availability Zones
- Application Load Balancer and target group
- Health checks
- Target-tracking scaling
- User Data or an image-based bootstrap method

## Constraints

- Run at least two healthy instances across separate Availability Zones.
- Do not expose administrative ports to the internet.
- Replacement and scaling behaviour must be observable.
- Prefer Free Tier eligible or low-cost resources where practical.

## Proof of completion

- Healthy load-balancer targets across two Availability Zones
- Evidence that an unhealthy or terminated instance was replaced
- Evidence of a scaling decision
- Architecture diagram and one reliability/cost trade-off

## Cleanup targets

Remove the load balancer, Auto Scaling resources, launch template, instances, and unattached storage created for the challenge.
