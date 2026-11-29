# LABOR54 funded work-order adapter requirements (proposed)

PAYRAIL retains exclusive payment authority; LABOR54 submits authorized commercial work orders, never raw wallet keys. All live settlement remains disabled under existing gates until independently validated. No new rail or escrow implementation is implied.

Use currency-specific integer minor units. Reject founder funding, unauthorized debt/top-ups, unverified provider rights, missing approval, insufficient cleared usable funds, negative amounts and nonpositive planned contribution. Available cost coverage = cleared customer funds expressly usable net of refund/obligation reserves + earned available funds net of reserves. Customer deposits are liabilities until recognized under applicable terms. Never assume credits are resellable. Require capacity, rate, metering, delivery and SLA evidence for compute.

Production requirements: authenticated evidence and authority, atomic reservations and release, idempotency/replay protection, concurrent oversubscription prevention, expiry/refund/dispute paths, independent AEGIS approval, reconciled receipts to FIN54. No double count of internal transfers. Bind receipt to identity, work order, currency, price, provider, usage, cost ceiling and approval.

First acceptance test: legitimate external customer payment -> authorized funded order -> verified delivery -> reconciled settlement with zero incremental founder funding. Offline reference evaluator cannot reserve funds or authorize live actions.
