# DevOps Quiz: DORA Metrics and CALMS

## Q1. Match each DORA metric to its definition

- **Deployment frequency:** How often a team deploys changes to production.
- **Lead time for changes:** The time from committing a change to deploying it in production.
- **Change failure rate:** The percentage of production deployments that cause a failure and require intervention, such as a rollback or hotfix.
- **Time to restore (MTTR):** The average time it takes to restore service after a failure.

## Q2. A team deploys once a quarter. Which metric is poor?

**Deployment frequency** is low: the team deploys only four times a year.

## Q3. What improves when the time from merging a PR to shipping it decreases?

**Lead time for changes** improves because the time between merge and deployment is part of the total time from commit to production.

## Q4. One in four deployments causes an incident. Which metric is this?

The **change failure rate** is **25%**. A higher rate is worse because it means a larger share of deployments causes failures.

## Q5. What does CALMS stand for?

**Culture, Automation, Lean, Measurement, and Sharing.**

## Q6. Do elite teams deploy less often but in bigger batches?

**False.** High-performing teams tend to deploy more often and in smaller batches. Smaller changes are easier to test and roll back if something goes wrong.

## Q7. Which practice improves MTTR the most?

**(b) Monitoring and alerting plus automated rollback.** Monitoring and alerts help teams detect failures sooner, and automated rollback can restore service faster.

## Q8. Which metrics measure throughput and which measure stability?

In the original four-metric model:

- **Throughput:** Deployment frequency and lead time for changes.
- **Stability:** Change failure rate and time to restore.

## Q9. Why do we run blameless postmortems?

We run them to understand what contributed to an incident without blaming individuals. The goal is to agree on concrete actions that reduce the chance or impact of similar incidents.
