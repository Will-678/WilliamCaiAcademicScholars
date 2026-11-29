# Independent audit, 2026-11-29

Snapshot: f6ca439d45e34d14f36f4aad51fae8098d9a9d37, latest worker commit November 23 at 17:08 UTC. Read AGENT.md, RESEARCH_WORKFLOW.md, available November 22 and 23 reports, company records, queue/state, decisions, improvement history, screen metadata, run105 validation and Python tools/tests. No reports exist for November 24 through 28 at this head. This is missing persisted output, not proof that scheduled tasks failed or were disabled.

## Main finding and proposed correction

The latest report is November 23 and uses November 20 closes. As of November 29 these closes are nine calendar days old, beyond the validator's seven day limit. Historical reports remain historical; consumers must not treat reports/latest.md as current. The shared branch does not expose the external runner's execution logs, so the cause of missing output cannot be diagnosed here.

Proposed next correction: a read-only publication freshness check that records actual New York review time, latest report publication time and latest saved worker time, and prominently discloses missed output before displaying any current conclusion. Test fresh, stale, missing and timezone boundary cases before implementing. Do not change task cadence or infer a failure from weekends alone. No code change applied this week because the dominant issue is missing operational output with an unverified cause; existing quote-age protection already blocks stale promotion.

## Executed checks

Reconstructed the relevant code and all 201 structured company records at the pinned head. Python unittest discovery: 31 tests passed. Initial local reconstruction omitted the template fixture, causing one test error; after retrieving the unchanged template the suite passed. No repository code was changed to make tests pass. Revalidated 201 records on the current clock: all structurally valid, zero attractive eligible. This proves neither facts nor source support. Queue diagnostic: 205 historical rows, 182 flagged. Rows are not unique companies.

The latest compiler report had 198 records; worker105 added SFM, BWXT, ALRM to reach201. All remain incomplete research, not completed deep reviews. Old leaders ZTS, GMED and CARG still have annual, accounting, call and peer gaps. EXEL polling remains disclosed as unsuccessful, not completed diligence. The prior queue checkpoint was adopted in saved worker output. Worker105 says pytest unavailable, but the existing suite is unittest and successfully runs here; use python3 -m unittest discover -s tests in that environment before assuming a test blocker.

Screen scope remains annual US GAAP USD, 4,404 revenue filers, 1,142 comparable rows, 419 preliminary passes. These are numeric screening counts, not current filing reviews or global coverage. Missing data must stay missing; no unit, period or currency normalization was changed. Fiscal-week records such as SFM require actual fiscal dates. Prose ratios and valuation estimates are not generally verified by structural validation.

## Three actual primary-source spot checks

* SFM: September27,2026 10-Q reports operating cash flow555,127 USD thousand for39weeks, supporting the record's rounded555.1M input. This is a fiscal39week flow, not a calendar nine month exact period. https://www.sec.gov/Archives/edgar/data/1575515/000157551526000060/sfm-20260927.htm
* BWXT: September30,2026 balance sheet reports cash568,526 USD thousand, supporting568.5M. Restricted cash is separately reported and must not be silently added to unrestricted liquidity. https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/bwxt-20260930.htm
* ALRM: September30,2026 liquidity table reports cash534,743 USD thousand, supporting534.7M. This does not by itself verify the convert-adjusted valuation or dilution assumptions. https://www.sec.gov/Archives/edgar/data/1459200/000145920026000019/alrm-20260930.htm

All three public filings were opened and the specific tables located. No personal information or repository text was sent in research requests. Latest filing coverage for every company was not independently re-established. Price agreement between aggregators still does not document independent upstream origins. No quote was promoted or newly confirmed.

## Limits and follow-through

No attractive legacy promotion was observed in current validation. Markdown-only legacy entries remain subject to the existing checkpoint. Unknown scores remain incomplete, not fabricated. Benchmarks and post-publication references remain pending. No matching elapsed30day evaluation is supported, and no return or outperformance assessment is made. Research started less than30days ago.

Preserved reports, company records, dated decisions, preferences, weights, thresholds and cadence. No new automation, permissions, services or PR. Saved this review and appended improvements only. Rollback reference: f6ca439d45e34d14f36f4aad51fae8098d9a9d37; revert the audit commit through a new commit, never reset the shared branch. Remaining blocker: external execution evidence is unavailable from these repository files; missing runs need diagnosis in the existing runner.
