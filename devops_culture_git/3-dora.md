## Q1. Match each DORA metric to its definition (deployment frequency, lead time for changes, change failure rate, time to restore / MTTR).

# deployment frequency :
The time needed for a team to deploy a project.

# lead time for changes :
The time needed by the team to apply the changes after a review.

# change failure rate :
The ratio between the changes and the riskes of making a mistake associated to it.

# time to restore (MTTR) :
Time needed for a team to repair issues.

## Q2. A team deploys once a quarter. Which metric is poor?
the deployment frequency metric is poor

## Q3. You shorten the time between merging a PR and shipping it to production. Which metric improves?
The lead time for change metric

## Q4. 1 deployment out of 4 causes an incident. Which metric is this, and is a high value good or bad?
It's the change failure rate metric, and a high value is a bad thing, it must be low.

## Q5. What does the acronym CALMS stand for?
CALMS stands for Culture, Automation, Leaning, Measurement and Sharing.

## Q6. True or false: "elite" teams deploy less often but in bigger batches. Justify your answer.
True, because before each deployment, the team verify in details that everything works perfectly. They take the time to make a good work so the deployment are also often very clean.

## Q7. Which practice improves MTTR the most?

(a) more manual approval steps
# (b) monitoring and alerting plus automated rollback
(c) batching deployments once a month

## Q8. Among the 4 DORA metrics, which measure throughput and which measure stability?
The deployment frequency and the lead time for changes measures throughput.
The change failure rate and the time to restore measures stability.

## Q9. Why do we run blameless post-mortems?
Because you can make a good analysis only after the work is complete to have all elements necessary to read it well.
