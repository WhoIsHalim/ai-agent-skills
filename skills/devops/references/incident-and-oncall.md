# Incidents, SLOs and on-call

Reliability is a budget you spend, not a state you reach. The job is to notice fast, decide with authority, and learn without blame.

## SLOs and error budgets

- Pick the user-visible signal: availability (successful requests / total), latency (share under a threshold), freshness (data age), or correctness.
- Write it as a target over a window: "99.9% of requests succeed over 28 days". That permits about 40 minutes of full failure in the window; the exact arithmetic matters less than agreeing on the number.
- The error budget drives the argument: while budget remains, ship features; when it is exhausted, reliability work takes priority. That conversation is the point of the SLO.
- Measure at the edge (load balancer, gateway) where the user's experience actually happens, not inside one service.

## Alert design

| Alert on | Not on |
|---|---|
| SLO burn rate (fast burn over 1 h, slow burn over 6 h) | Raw CPU or memory |
| Error rate above a threshold for 5+ minutes | A single failed request |
| p99 latency above the user-facing budget | Average latency |
| Queue depth growing for 15+ minutes | Queue depth at an instant |
| Certificate or credential expiry within 14 days | Nothing until it breaks |

Every alert needs: what it means, a link to the runbook, the dashboard, and the owner. An alert that fires without a human action within a week is deleted or fixed.

## During an incident

1. **Declare it.** One person says "this is an incident", opens a channel, and states the user impact in one sentence.
2. **Assign roles:** incident commander (decides), communications (updates status and stakeholders), and operators (change things). The commander does not debug.
3. **Stabilise first.** Roll back, fail over, disable the feature, scale up. Understanding comes after the bleeding stops.
4. **Keep a timeline** with timestamps as you go; memory rewrites itself within an hour.
5. **Update on a cadence** (every 30 minutes) even when there is nothing new, so people stop asking.
6. **Close deliberately:** confirm recovery with the same signal that detected the failure, then say it is resolved.

## After

- A blameless review within a week: what happened, what made it worse, what made it better, and what changes.
- Every action item gets an owner and a date, and the items are tracked like any other work. Postmortems with unowned actions are theatre.
- Look for the class, not the instance: if a missing timeout caused it, find every missing timeout.
- Feed the result back: a new alert, a runbook step, a test, or a guardrail in the pipeline.

## On-call that does not burn people out

- Rotate weekly, hand over with a written summary of open issues and fragile areas.
- Page only for user-visible impact; everything else is a ticket.
- Cap the number of pages per shift and treat hitting the cap as a reliability bug.
- Give the on-call authority to roll back and to disable features without asking.
- Compensate the time, and let people swap shifts without friction.

## Small-team version

If there is one engineer: define three SLOs, two alerts (errors and latency), one runbook page, and one scheduled hour a week for reliability work. That is the minimum that turns "it is down and nobody knows" into a process.
