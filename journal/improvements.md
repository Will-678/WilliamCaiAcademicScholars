# Research process improvements

## 2026-11-06, method 2.0
Baseline research branch commit: a088cc2010af702963bcf176fdc456afe1d7ffd8.
Reason: the first reports and screener revealed reproducible data and provenance weaknesses.

Implemented:
* Missing capital spending stays missing, rather than becoming zero free cash flow spending.
* Flow periods and balance dates must align; dates, tags and accessions remain attached.
* Zero denominators, conflicting revenue tags, nonfinite facts and tiny equity are handled explicitly.
* The numeric screen has coverage metadata and is labelled an annual preliminary ranking.
* Structured research records and a deterministic promotion checker block unsupported attractive ratings.
* Quote agreement, underlying source independence, score sums and cash flow arithmetic are checked.
* A documented queue, countercase, staged valuation, immutable reports and decision history guide both tasks.
* Unconfirmed historical benchmark references remain pending.
* Sunday quality reviews and an independent weekly audit support continuing improvement.

Validation: 25 offline regression tests passed using synthetic fixtures. The blank research template is a valid incomplete draft and is blocked from promotion. No fixture represents a real recommendation.
Live source access and a worker run must be checked separately; offline success does not establish investment performance or source truth.
Preserve the existing portfolio preferences and schedule. Do not weaken requirements or tune scores to a few winners.

## Live verification completed, 2026-11-06

The corrected four hour worker finished and pushed its output in commit d64beccea270fe2b6b1b5ffc54516dfe90d64f14.
The live annual screen observed 4,392 revenue filers, 1,142 comparable rows and 419 preliminary passes. The reduction from the earlier screen reflects exclusions for missing spending, mismatched periods and other disclosed gaps, not a change to the market.

The worker saved EXEL and USLM markdown and structured records, a persisted queue, decisions and validation results. Both records passed the structural/arithmetic checker but remained ineligible for an attractive label. Missing independent quote confirmation, incomplete valuation and accounting review remained explicit; total scores stayed null. The benchmark stayed pending and no paper reference was fabricated.
The two saved records were independently fetched from GitHub and rechecked with the published validator locally, exit code 0, with the same promotion blockers.

The repository attachment and both method 2.0 task briefs are saved. An independent weekly ChatGPT quality review is enabled for Sunday mornings, in addition to the compiler's documented Sunday retrospective.
Remaining: observe the next morning compilation and future scheduled runs; finish missing source evidence; expand international coverage only when reliable authorized data exists. No investment edge or performance claim is established.

## 2026-11-08 independent audit

Fixed stale quote eligibility when an old record is revalidated. Reproduced with a failing regression, then all 26 tests passed; all 26 saved real records remained structurally valid and none attractive-eligible. Three specific financial claims were checked against primary filings. Remaining priorities: annual filing versus XBRL provenance, independent quote origins, peer/accounting gaps and honest depth counts. Full evidence: reviews/2026-11-08-independent.md. Rollback versions of the two changed code/test files are at 85d19726c0ce76bf8a5f9001641a04fb48361d48; restore through a new commit, never a reset. No strategy thresholds or task cadence changed.

## 2026-11-08 compiler review
Validator no longer counts XBRL or submissions API URLs as the annual filing read (evidence: five records labelled companyfacts as annual_filing). Regression test added; 27 tests pass; 26 records still valid, 0 eligible. Rollback reference 50e22e01ab5b519a4a389f03310742cd5754d604 for tools/validate_research.py and tests/test_research_quality.py. Details in reviews/2026-11-08.md.

## 2026-11-15 independent audit

Required explicit documented underlying quote origins before sources count toward independent confirmation. New regression failed before the fix; all 28 tests passed afterward. All 105 current records remain structurally valid and none attractive-eligible. Spot-checked ADMA, FSS and PM figures against primary filings. Added reporting of an existing leader's gap attempt/outcome to address recurring breadth-over-depth drift. Source flags and ratings were not backfilled. Full report: reviews/2026-11-15-independent.md. Rollback versions for changed validator, tests and workflow: e71a5351372e70d2ca5fe66acea0cd34c61cc2d9, restored only through a new commit. No score thresholds or cadence changed.

## 2026-11-15 compiler review
No additional code change; the independent audit's quote origin fix covers the main issue found. Recommendation recorded: deepen leaders before adding more records. Details in reviews/2026-11-15.md.

## 2026-11-22 independent audit

Finding: stale queue quote-verification assertions and overdue historical work obscure unfinished diligence; NVR buyback/FCF narrative understates cash consumption. Evidence: 190 queue rows, 94 overdue, 95 flagged, USLM/EXEL quote contradictions, CPRX markdown-only; 188 structurally valid records, none eligible attractive. Actual SEC primary checks support HUBS/TREX revenue; NVR OCF 412.096M less capex29.879M gives382.217M FCF, so1242.774M buybacks/FCF=3.2515x rather than1.8x. See reviews/2026-11-22-independent.md for direct evidence and limitations.

Change: added read-only tools/queue_quality.py with a worker/compiler checkpoint; appended NVR.md and decision-log correction without changing rating or overwriting history. Tests: baseline28passed; new regression first failed with missing module; final31passed (stale quote contradiction, missing legacy, valid-origin fixture and nonmutation). All188 live records structurally valid on current clock; this does not prove facts. Queue checker intentionally exits1 with disclosed problems. Remaining:179annual-reading blockers,188independent-origin blockers, no completed scores, repeated gap attempts without closure. No performance claim or model tuning.

Rollback commit reference: 63e83404f25a9bd28cb5003744d40d39ddc8d9a2. Revert the audit change with a new commit, preserve subsequent shared work; no reset/force push. Prospective proposal only: encode consequential prose ratios as sourced structured calculations. No cadence or preference changes.

## 2026-11-22 compiler review
No code change. Evidence reviewed: 188 valid records, 0 eligible, queue check 94 overdue rows; the independent audit's queue checkpoint already covers the main defect. Recommendation only: close one named leader gap per week before adding records. Details in reviews/2026-11-22.md. No weights, thresholds, preferences or cadence changed.


## 2026-11-29 independent audit

Main finding: no persisted reports November24 through28; latest worker November23, latest report November23 with November20 closes, now nine days old. Existing quote-age guard prevents stale promotion. Proposed read-only publication freshness disclosure with fresh/stale/missing/timezone regression cases; no code implemented without diagnosing runner evidence. Reviewed201 structured records, seven-day available reports, queue, decisions, metadata and tools. Re-executed31 unittest tests successfully and201 validations (all structurally valid, zero attractive eligible). Queue205historicalrows,182flagged. Primary filings support SFM OCF555.127M (39weeks), BWXT cash568.526M and ALRM cash534.743M. Structural validity is not factual verification. Full evidence and source links: reviews/2026-11-29-independent.md. Saved review only; no investment model or cadence change. Rollback commit reference f6ca439d45e34d14f36f4aad51fae8098d9a9d37, restore via a new revert commit. Blocker: external runner execution logs unavailable in repository; no cause inferred.


## 2026-12-06 independent audit

Finding: no saved research since November23; latest report13calendar days old, November20prices16days old. Implemented read-only tools/report_freshness.py and workflow disclosure checkpoint; no scheduler diagnosis or cadence change. Regression initially failed (missing check);34unittest tests now pass, including stale/missing/future output and New York midnight. Revalidated201records, all structurally valid, zero attractive eligible; validity is not factual proof. Primary SEC tables support SFM39week OCF555.127M, BWXT cash568.526M and ALRM cash534.743M with period/currency/restricted-cash distinctions. Remaining: execution logs unavailable, current filings/quote origins/leader diligence and benchmark inputs incomplete. Full evidence: reviews/2026-12-06-independent.md. Rollback commit reference 9520d3f8f0be80c5ba5db5bd06961543beb955aa, revert via new commit, never reset. No score tuning, preferences or automations changed.


## 2026-12-13 independent audit

Finding: no saved worker/report since November23; report20days old, November20prices23days old. Reviewed201company records, decisions, queue, metadata, tools and absent seven-day reports. All34tests pass,201records structurally valid, zero attractive eligible; all205historical queue rows flagged. Three actual SEC table checks support SFM OCF555.127M, BWXT cash568.526M and ALRM cash534.743M, with fiscal period and restricted-cash distinctions. Validation is not factual proof. No additional code change justified: existing quote-age and report-freshness guards cover reproducible promotion risks. Proposed follow-through remains existing-runner execution-log diagnosis; logs unavailable here. Full evidence reviews/2026-12-13-independent.md. Saved review and this entry only. Rollback commit reference 12d4d0005b00c7ac22223cd32299e608bffb6260, revert via new commit. No cadence, model, preference or automation changes.


## 2026-12-20 independent audit

Finding: no saved worker/report since November 23; latest report 27 calendar days old, November 20 closes 30 days old. GitHub Actions endpoint returned zero runs and branch has no workflow files, so external worker logs remain unavailable; no cause inferred. Rebuilt pinned runtime inputs and ran 34 unittest tests, all passed. All 201 records structurally valid, zero eligible attractive, 201 null scores. Queue: 205 historical rows flagged, 203 overdue. Saved blockers: 192 annual-reading, 201 independent quote-origin. Three actual issuer SEC releases support ZTS adjusted EPS guidance 6.25 to 6.35, GMED revenue cut to 3.09B and CARG revenue guidance 1,011.5 to 1,016.5M. These are historical management claims, not verified current forecasts. Structural validation is not factual proof. No further tested code correction merits application; existing age guards cover reproducible stale promotion. Proposed follow-through remains existing external runner execution/persistence-log diagnosis. Saved review and this entry only. Evidence: reviews/2026-12-20-independent.md. Rollback commit reference e75221f296a0f8109cdab3b05831c1916c52969c, revert through new commit. No performance assessment without matched post-publication benchmark/stock inputs; no cadence, model, preference or automation change.


## 2026-12-27 independent audit

No new research persisted since November23; latest report34days old, November20closes37days old. Reviewed420relevant files, including201structured records. Reran34unittest tests successfully and all201validations (structurally valid drafts, zero eligible attractive, all scores null). Queue205historical rows flagged,203overdue. Three actual SEC issuer releases support ZTS Q3 GAAP NI591M/down18%, GMED additional500Mbuyback authorization (not actual spend), and CARG Q3continuing-operations revenue258.4M/up12%. Structural validation is not factual proof. GitHub Actions again returns zero runs; external execution/persistence logs still unavailable. No additional code change justified because existing freshness guards cover reproducible stale-output risks. Full evidence: reviews/2026-12-27-independent.md. Saved review and this append only. Rollback commit reference a7b092566ffb27248e2b5aa54815eada8cf2928c, revert via new commit. No model, threshold, preference, cadence or automation changes; no performance assessment without matched post-publication inputs.
