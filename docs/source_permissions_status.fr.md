# Permission and suspension status

Updated on 29 November 2026. This document records completed actions and open
questions; it is not a legal conclusion.

## Application and automation

The three GitHub workflows (`ci.yml`, `extract.yml`, `publish_gold.yml`) were
removed from `main`. Git history was rewritten and pushed during suspension.
This does not remove previously downloaded copies, forks or external caches.

On 29 November, the GitHub inventory identified 26 historical Actions runs and
two log artifacts. They were deleted using the authenticated API; subsequent
checks returned zero runs, zero artifacts and zero Actions caches. The API listed
no forks or releases. One closed pull request (#1) retains a read-only GitHub
reference to an old commit. Purging that reference and cached commit views
requires GitHub Support. Request #5073592 was submitted on 29 November. Support
initially closed it because the account did not have a paid plan covering that
assistance. A follow-up containing the fixed list below and a request for routing
guidance was submitted; the interface confirmed three comments and reopened status.
The request describes the facts without alleging a secret leak. Submission does
not establish purge eligibility or completion. Third-party clones cannot be erased
from this repository. Zero Actions caches does not establish zero cached commit views.

At the remote inspection of commit `904f472`, `dashboard.py` still defined
`render_dashboard()`, but `main()` did not call it. The subsequent fix entirely
removed the renderer, snapshot loader, secret access and MotherDuck connection
from the application. The file contains only the suspension notice. A renderer
backup is retained locally outside Git. Verification on 29 November: Git confirmed
the push of `2dda73c`, then the cleaned history at `0e7bfa2`; `git ls-remote`
confirmed the cleaned remote head. The hosted application was opened in a browser,
and its accessibility tree showed only the title and suspension notice, without
sports tables.

## Effective MotherDuck access revocation

A software gate blocks `configure_motherduck_share.py` before token acquisition or
connection, and also protects direct calls to its configuration function, unless
valid committed permission evidence exists. The required file is intentionally
absent. See the [rights gate contract](rights_gate.fr.md). This check is not
permission and does not replace review of the agreements.

The same check protects `archive_sources.py`, with or without `--pin`, and
`publish_motherduck.py`, including direct calls to their write functions. Each
operation requires its own committed evidence. All required files are absent.

The administrative inventory identified `bmw_gold`, a share of `bmw_analytics`
owned by the `bmw_pipeline` service account. It was restricted, with a grant to
the `explorer` role.

After explicit authorization to use the owner's service-account session, the
`explorer` grant was removed. The interface confirmed a restricted share with no
specified users or roles. The share object still exists; it was not deleted.
The privileged session was closed after the operation.

Verification using the existing dashboard token: after `REFRESH DATABASES`, a read
of `bmw_analytics.main.race_car_summary` failed with
`CatalogException: Share does not exist 'bmw_analytics'!`.
The consumer account therefore could no longer read that publication through the
share. This verification relied on an actual access attempt, not only the UI or README.

## Archive and cloud data still retained

Previously collected source files are still retained in the MotherDuck archive
under the owner's control. Cloud retention predates the permission review.
No permission for cloud retention is established in our records: its status is
pending clarification, not authorized.

The archive and transformed cloud tables have not been deleted. Automated renewal
and publication are stopped. Revoking the share removes consumer access; it does
not remove the owner's data or previously retrieved copies.

Local data is retained. Neither stopping automation nor downloading manually
establishes permission for reuse.

## Permission request and open questions

The initial request was sent on **28 November 2026 at 21:41** to
**info@imsa.com**, with a subject beginning "Permission request for IMSA timing data
use in an independent...". Screenshots of the sent message supplied during review
establish this submission. Status: **awaiting a response**.

Its scope includes historical and future reports, scheduled rate-limited
collection, private local or cloud storage, transformations and derived statistics,
attributed charts and observations on a free dashboard, public telemetry subject
to conditions, and redistribution only if separately authorized. Sending the
request does not constitute permission.

A subsequent follow-up was drafted with a narrower scope: historical reports,
private storage, derived statistics and free charts. Its submission is not
established by the available evidence; it does not replace the initial request's
scope in this register. Consulted evidence and uncertainties are recorded in the
[source reuse inventory](source_reuse_inventory.fr.md).

Cloud retention and future use remain to be clarified. The project is not described
as fully stopped: sports-data display, GitHub workflows and consumer access are
suspended; data remains locally and in MotherDuck. Development code remains present.

## Git history: fixed scope sent to Support

No further force-push is planned. Subsequent changes use ordinary commits.
Fixed list for GitHub review: `f19c775`, `2dda73c`, `904f472`, `813b919`,
`4560a07`, `ae974d34`, and `refs/pull/1` (including `refs/pull/1/head`).
Ticket #5073592 covers residual references and cached views; no removal of those
references is claimed until Support performs it.

## Qualification documents

Detailed qualification and seasonal coverage reports have been withdrawn from
the current public content and replaced with notices. The real-data benchmark
report with per-source details has also been withdrawn. Originals are retained
locally in the ignored directory `data/private_documentation_backup/2026-11-29/`.
The decision and its limits are recorded in the
[publication decision](qualification_publication_decision.fr.md).
