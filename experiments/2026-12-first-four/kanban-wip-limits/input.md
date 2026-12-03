---
title: "Kanban (development) and work-in-progress limits, with the lead of Little's law"
source: "English Wikipedia, articles 'Kanban (development)' and 'Little's law' (excerpts, citation markers and templates removed)"
source_url:
  - https://en.wikipedia.org/wiki/Kanban_(development)
  - https://en.wikipedia.org/wiki/Little%27s_law
revision_id:
  - "Kanban (development): 1388245126"
  - "Little's law: 1388176106"
retrieved: 2026-12-03
licence: CC BY-SA 4.0
attribution: Wikipedia contributors; text from the revisions above, available under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
content_type: professional method (non-STEM, no physical model; Little's law applies)
---
## Kanban

Kanban (Japanese: 看板, meaning signboard or billboard) is a lean method to manage and improve work across human systems. This approach aims to manage work by balancing demands with available capacity, and by improving the handling of system-level bottlenecks.

Work items are visualized to give participants a view of progress and process, from start to finish—usually via a kanban board. Work is pulled as capacity permits: members start work on an item only when there is a clear signal that there is capacity to do so.

A Kanban Board represents the system's Definition of Workflow and requires the following minimum elements:

* A definition of the individual units of value that are moving through the workflow. These units of value are referred to as work items (or items).
* A definition for when work items are started and finished within the workflow. Your workflow may have more than one started or finished point depending on the work item.
* One or more defined states that the work items flow through from started to finished. Any work items between a started point and a finished point are considered work in progress (WIP).
* A definition of how WIP will be controlled from started to finished.
* Explicit policies about how work items can flow through each state from started to finished.
* A service level expectation (SLE), which is a forecast of how long it should take a work item to flow from started to finished.

The Kanban Method is a specialized and detailed extrapolation of Kanban. As described in books on The Kanban Method for software development, the two primary practices of The Kanban Method are to visualize work and to limit work in progress (WIP). Four additional general practices of The Kanban Method listed in Essential Kanban Condensed are to make policies explicit, manage flow, implement feedback loops, and improve collaboratively.

## Managing workflow

Kanban manages workflow directly on the kanban board. The WIP limits for development steps provide development teams immediate feedback on common workflow issues.

For example, on the kanban board shown above, the "deployment" step has a WIP limit of five and there are currently five epics shown in that step. No more work items can move into deployment until one or more epics complete that step (moving to "delivered"). This prevents the "deployment" step from being overwhelmed. Team members working on "feature acceptance" (the previous step) might get stuck because they can't deploy new epics. They can see why immediately on the board and help with the current epic deployments.

Once the five epics in the "deployment" step are delivered, the two epics from the "ready" sub-column of "feature acceptance" (the previous step) can be moved to the "deployment" column. When those two epics are delivered, no other epics can be deployed (assuming no new epics are ready). Now, team members working on deployment are stuck. They can see why immediately and help with feature acceptance.

This workflow control works similarly for every step. Problems are visual and evident immediately, and re-planning can be done continuously. The work management is made possible by limiting work in progress in a way team members can see and track at all times.

## Little's law

In mathematical queueing theory, Little's law (also result, theorem, lemma, or formula) is a theorem by John Little which states that the long-term average number of customers (L) in a stationary system is equal to the long-term average effective arrival rate (λ) multiplied by the average time that a customer spends in the system (W). Expressed algebraically the law is

L = λW.

The relationship is not influenced by the arrival process distribution, the service distribution, the service order, or practically anything else. In most queuing systems, service time is the bottleneck that creates the queue.

The result applies to any system, and particularly, it applies to systems within systems. For example in a bank branch, the customer line might be one subsystem, and each of the tellers another subsystem, and Little's result could be applied to each one, as well as the whole thing.

### Finding response time

Imagine an application that had no easy way to measure response time. If the mean number in the system and the throughput are known, the average response time can be found using Little's Law:

mean response time = mean number in system / mean throughput

For example: A queue depth meter shows an average of nine jobs waiting to be serviced. Add one for the job being serviced, so there is an average of ten jobs in the system. Another meter shows a mean throughput of 50 per second. The mean response time is calculated as 0.2 seconds = 10 / 50 per second.
