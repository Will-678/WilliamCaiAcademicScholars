# Independent audit, 2026-12-20

Snapshot: e75221f296a0f8109cdab3b05831c1916c52969c, branch claude/hopeful-hamilton-8b3avz. Latest saved research worker and report remain November 23. The December 13 commit is an audit, not new research. No reports exist for December 14 through 20. The last report is 27 calendar days old; November 20 closes are 30 calendar days old.

## Scope

Read AGENT.md, RESEARCH_WORKFLOW.md, available latest report, company JSON and markdown files, decision history, queue/state, improvements, screen metadata, saved run105 quality output and relevant Python tools/tests. Retrieved 420 relevant files after retrying one unsuccessful LULU.json retrieval. There were no reports in the requested seven-day window. Restored runtime inputs from the pinned repository after workspace maintenance removed previous local copies.

Checked GitHub Actions runs using the repository endpoint: total_count=0, workflow_runs empty. No .github workflow files exist in the branch tree. This rules out finding the missing external worker's logs in the returned Actions records; it does not establish that the external worker failed, was disabled or never attempted execution. Its execution evidence remains unavailable here.

## Verification results

Reconstructed unchanged code, tests, template and all 201 company JSON records and ran python3 -m unittest discover -s tests: 34 tests passed. Re-executed tools/validate_research.py with the current clock: 201 structurally valid, zero eligible attractive. All 201 scores/totals remain null. Status counts: 196 watch, two avoid, three insufficient_evidence. These are saved research records, not completed deep reviews.

Queue diagnostic on December 20: 205 historical rows, all 205 flagged; 203 overdue. Row count is not unique-company count. Saved run105 validation shows 192 annual-document reading blockers and 201 independent quote-origin blockers. Revalidation still does not establish factual support, primary-source reading depth or current filing coverage. Valid incomplete drafts are allowed; validity is not promotion.

Screen metadata remains November 22: 4,404 supported revenue filers, 1,142 comparable rows and 419 preliminary passes. Coverage is annual US GAAP USD, not global, current quarter or valuation. Missing capex and inconsistent periods remain excluded rather than zero-filled. Fiscal-week dates, currencies, million/thousand conversions and continuing-operations versus consolidated bases must remain explicit. Structured arithmetic cannot establish every prose ratio or reconcile unexplained accounting adjustments.

## Three consequential primary-source checks

Opened the actual issuer earnings releases filed with SEC and located guidance tables:

* Zoetis: the November 5 release states full-year 2026 adjusted diluted EPS guidance USD 6.25 to 6.35, raised from 6.15 to 6.25. This supports the saved thesis's management-adjusted guidance claim. The same table gives reported diluted EPS 5.50 to 5.60, so these earnings bases must not be interchanged. This verifies what management said on November 5, not the current forecast. https://www.sec.gov/Archives/edgar/data/1555280/000155528026000048/exhibit99q32026.htm
* Globus Medical: the November 5 release updates 2026 revenue guidance to USD 3.09 billion from USD 3.18 to 3.22 billion, while reaffirming non-GAAP diluted EPS 4.95 to 5.05. This supports the recorded revenue-guidance cut; it does not by itself prove what caused a subsequent share-price move. https://www.sec.gov/Archives/edgar/data/1237831/000162828026071042/gmed-q32026ex991.htm
* CarGurus: the November 5 release gives full-year 2026 revenue guidance USD 1,011.5 to 1,016.5 million and growth 11.5% to 12.1%, supporting the saved record. Non-GAAP earnings guidance and continuing-operations definitions remain separately labelled in the source. https://www.sec.gov/Archives/edgar/data/1494259/000119312526449825/carg-ex99_1.htm

Public requests contained only public company source URLs and financial-table search terms. No personal details, credentials or repository text were sent to research sites. Latest filing completeness for every company was not independently re-established.

## Findings and decision

No further code correction is justified this week. Existing quote-age and report-age checks cover the reproducible stale-output risks. Adding more checks does not restore research execution. No untested code was applied; no regression was added without a new fix. The saved report should be treated as historical research.

Quote publisher agreement still does not verify independent upstream origins. No quote or legacy record was promoted. Historical scores were not backfilled. Leader gaps persist in ZTS annual/history, GMED call/accounting and CARG reconciliation/peers. Repeated EXEL submissions polling did not establish a court ruling; old December 3 event references must not be reused as upcoming events. Queue creation has not demonstrated diligence completion.

The missing-output issue warrants inspecting the existing runner's last attempted execution, outcome and persistence errors. GitHub Actions cannot supply these external logs based on the returned evidence. Keep this as a concrete operational blocker; no task enablement, cadence, permission or credential changes are supported.

Some 30-day horizons have elapsed. Matching independently verified post-publication stock and benchmark observations, with consistent dividend/split/currency treatment, remain unavailable; no paper-performance calculation or skill claim is made. Historical pre-publication closes are not paper entries.

## Persistence and rollback

Changes limited to this dated review and an appended journal/improvements.md entry. Preserve all historical reports, research and dated decisions. No score weights, thresholds, model proposals, preferences, trades, brokerage access, paid services, automations or permissions changed. Recheck the shared head and use an expected-head, non-forced update. Rollback reference: e75221f296a0f8109cdab3b05831c1916c52969c; revert the audit commit through a new commit, never reset the shared branch.
