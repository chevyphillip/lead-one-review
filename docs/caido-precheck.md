# Caido pre-project check

Every engagement gets a dedicated Caido project. The lead assigns one setup agent after scope confirmation and before reviewer dispatch. The standalone host preflight needs no project.

Give the setup agent the engagement ID, approved Caido instance, project receipt from any earlier attempt, capture permissions, and permitted HTTP routes. Keep the setup agent and watcher outside the ten reviewer seats.

## Project and capture

1. Reserve an isolated Caido instance or exclusive use of its active project throughout capture.
2. Look up the recorded project ID with `caido_list_projects`. Confirm its binding to this engagement.
3. For a new engagement, create one project with `caido_create_project`. Use a unique, non-sensitive engagement ID in its name.
4. Return the project ID to the lead immediately. Reconcile an uncertain create by listing projects before any further creation.
5. Select that ID with `caido_select_project`. Read it back with `caido_list_projects` and verify `isCurrent`.
6. Show the owner **Caido → [project name and ID] → HTTP History**. Record the locator in the run record.

A name match alone cannot establish ownership. If another run owns the instance, wait for isolation or release. An ambiguous create or ownership conflict goes to the lead. On a retry, reuse the bound project ID. Keep the exclusive reservation until every capture producer stops.

## Prove each HTTP route

For each approved sending client and route, send one harmless, credential-free marker to the owner's approved fixture through that client's configured Caido proxy. Use a distinct, non-sensitive marker for correlation. Keep provider, control-plane, and unrelated host traffic outside the proxy. Only route data approved for storage in this project.

Use `caido_list_requests` with the exact fixture host and marker filter. Recheck the active project ID. Give the owner the HTTP History request ID, method, and response status for that route. Keep URLs with private values, headers, bodies, and raw captures out of the shared record.

Release a route for its approved work only after its own marker has a matching response in that project. A marker from one client proves only that client's route. Check each authorized request against its history receipt. Pause affected traffic on a missing receipt, project switch, proxy change, or logging failure. End capture before releasing the reservation.

For an evidence-only engagement, create or select the dedicated project and record **no HTTP planned** beside the history locator. Leave capture coverage open until an approved route produces a receipt. Reviewers read only their assigned artifacts.

Caido shows proxied requests and their responses in HTTP History. [Caido HTTP History guide](https://docs.caido.io/app/quickstart/http_history.html)
