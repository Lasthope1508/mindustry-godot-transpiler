# Windows batch — main N2606–N2610 integration

Final acceptance update (2026-12-08): integrated source `a2bc5b0e6` passes mirror803 and full7,970/180, zero failures/errors/skips. See [final batch report](2026-12-08-windows-n3014-n3017-final-batch.md) and published evidence. Earlier local/pending wording below records the per-slice stage before this final gate.

Status: integration checks and fresh final batch gate PASS. Final integrated source a2bc5b0e6 passes mirror803/full7,970/180; the linked 2026-12-08 report contains its evidence and PR #50 is the publication vehicle. No merge is claimed here.

Own parent: `10bb83c93882fba01b8c245d5c569c95e2d4fc6e`.
Incoming main: `dac3e34a0dcc7d009941c961ef772291f9422819`.
The earlier full7,841/179 result remains valid only for tested source `7ff856273be0dff92d6e748dd92d816197e3ca3b`; it is not a full gate for this changed integration.

A restricted remote.origin.fetch refspec mapped only c06-proof. `git fetch origin main` updated FETCH_HEAD but left origin/main stale. Git ls-remote and GitHub git/ref/heads/main exposed the mismatch; an explicit main-to-origin/main refspec corrected the local tracking ref. Future latest-main reviews must compare the live remote ref, not assume that fetch updated the tracking ref.

Three canonical JSON conflicts were resolved by strict three-way additive union. Every entry/value from both parents is preserved; simultaneous differing non-dict changes are rejected. Incoming VM source/test files match main exactly after newline normalization; existing own receiver/emitter/test/fixture files match the own parent exactly. No VM behavior or assertions were changed. Canonical totals: ledger2,063, registry13,162, schemas4,036.

Six validators PASS. Fresh selected verification:147 tests (115 static plus32 wiring),0 failures/errors/skips; wiring250 subtests. Existing matching Linux proof evidence for incoming implementations is accepted, without separate Windows debt runs. The mandatory final full gate subsequently passed on source a2bc5b0e6 as documented above.

The first raw-idempotency check stopped because registration normalized the three newly union-written JSON files from LF to Windows CRLF. The RED result is retained. Independent byte/JSON comparison confirms only newline changes, and all parent values remain. A fresh attempt with unchanged assertions then confirmed byte-idempotency and147-test PASS.

Detailed source union hashes, original idempotency RED, normalized-byte diagnosis, validators and selected logs are published in the [main integration archive](evidence/2026-12-08-windows-n3014-n3017-final-batch/main-integration-evidence.zip), with its digest in the linked final batch report. Original copies remain in the external task-state directories `windows-batch-n3014-n3016-integration-dac3e34a-20261207` and `windows-batch-n3014-n3016-integration-dac3e34a-normalized-20261207`.
