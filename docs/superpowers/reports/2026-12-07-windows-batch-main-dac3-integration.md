# Windows batch — main N2606–N2610 integration

Status: local integration checks PASS; fresh final batch full gate and publication of this integration remain pending. PR #50 currently publishes the earlier accepted batch, not this merged source tree.

Own parent: `10bb83c93882fba01b8c245d5c569c95e2d4fc6e`.
Incoming main: `dac3e34a0dcc7d009941c961ef772291f9422819`.
The earlier full7,841/179 result remains valid only for tested source `7ff856273be0dff92d6e748dd92d816197e3ca3b`; it is not a full gate for this changed integration.

A restricted remote.origin.fetch refspec mapped only c06-proof. `git fetch origin main` updated FETCH_HEAD but left origin/main stale. Git ls-remote and GitHub git/ref/heads/main exposed the mismatch; an explicit main-to-origin/main refspec corrected the local tracking ref. Future latest-main reviews must compare the live remote ref, not assume that fetch updated the tracking ref.

Three canonical JSON conflicts were resolved by strict three-way additive union. Every entry/value from both parents is preserved; simultaneous differing non-dict changes are rejected. Incoming VM source/test files match main exactly after newline normalization; existing own receiver/emitter/test/fixture files match the own parent exactly. No VM behavior or assertions were changed. Canonical totals: ledger2,063, registry13,162, schemas4,036.

Six validators PASS. Fresh selected verification:147 tests (115 static plus32 wiring),0 failures/errors/skips; wiring250 subtests. Existing matching Linux proof evidence for incoming implementations is accepted, without separate Windows debt runs. Mandatory final full gate on the next batch tree remains pending.

The first raw-idempotency check stopped because registration normalized the three newly union-written JSON files from LF to Windows CRLF. The RED result is retained. Independent byte/JSON comparison confirms only newline changes, and all parent values remain. A fresh attempt with unchanged assertions then confirmed byte-idempotency and147-test PASS.

Detailed source union hashes, original idempotency RED, normalized-byte diagnosis, validators and selected logs are retained in the external task-state directories `windows-batch-n3014-n3016-integration-dac3e34a-20261207` and `windows-batch-n3014-n3016-integration-dac3e34a-normalized-20261207`. This local report does not claim those external records are already published. Evidence packaging follows final batch acceptance.
