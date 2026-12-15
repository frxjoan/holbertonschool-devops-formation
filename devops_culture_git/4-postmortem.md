# PixelCart incident: blameless postmortem

## Timeline

| Time | Event |
| --- | --- |
| Friday, 5:52 p.m. | A database URL containing a typo was applied directly in production. This triggered the checkout incident, although the exact start of the outage was not confirmed. |
| Friday, 8:30 p.m. | A customer reported the checkout failure on social media. |
| Saturday, 9:15 a.m. | The team became aware of the incident after seeing the customer reports. |
| Saturday, 11:40 a.m. | The database URL was corrected and checkout service was restored. |

## Systemic causes and affected DORA metrics

| Systemic problem | DORA metric affected |
| --- | --- |
| Production configuration was edited manually, with no production-like environment or automated checkout test to catch a bad value before release. | **Change failure rate:** Invalid configuration can reach production and cause a deployment that requires intervention. |
| Checkout had no automated monitoring or alerts, so the team relied on customer reports. | **Time to restore (MTTR):** The team could not start recovering the service until it knew there was an incident. |
| The responder lacked production access, there was no reliable deployment record, and rollback was not straightforward. | **Time to restore (MTTR):** The team had to reach someone with access and reconstruct the change before it could restore service. |
| Releases relied on manual file transfers and direct configuration edits. | **Lead time for changes:** Manual steps and handoffs can add time between committing a change and shipping it to production. |

## Three priority actions

1. **Monitor checkout and alert a named on-call responder.** Run a synthetic checkout check and route failures to the person on duty. This lets the team respond without waiting for a customer report. **Metric: time to restore.**
2. **Make releases traceable and reversible.** Record the deployed application and configuration versions, keep a known-good release, and give the on-call responder the access and instructions needed to roll back. This lets the team restore service without having to reconstruct the deployment first. **Metric: time to restore.**
3. **Automate deployments with a validation step.** Deploy through a single pipeline that checks database connectivity and tests checkout in a production-like environment before promotion. This catches errors like the bad database URL before release and replaces repeated manual steps. **Metrics: change failure rate and lead time for changes.**
