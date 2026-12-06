# Independent audit, 2026-12-06

Snapshot 9520d3f8f0be80c5ba5db5bd06961543beb955aa. Read standing AGENT.md and RESEARCH_WORKFLOW.md, company JSON records, decisions, queue/state, improvements, annual screen metadata, saved validation and Python tools/tests. There are no reports in the latest seven days, November30 through December6. Latest report remains November23; latest worker remains November23. The November29 commit was an independent review, not resumed research. Saved prices dated November20 are sixteen calendar days old.

## Applied correction

Implemented the prior review's proposed read-only report-age check in tools/report_freshness.py and added a workflow checkpoint. It derives report dates from dated filenames using the actual New York review date, ignoring latest.md and commit timestamps. Missing, future and older-date output are explicitly flagged. This is a calendar-day disclosure, not a scheduler diagnosis or market-session test. It does not verify latest.md's content or detect a stale alias when a newer dated report exists; consumers must also compare the alias with that report.

Regression first failed because the check did not exist. After implementation all34 unittest tests passed, including stale November23 output, New York midnight boundary, missing output and future report cases. Original31tests also passed. Current snapshot reproduces latest report November23, age13days on December6. The command is intended for existing workflows; no automation or cadence was changed.

Re-executed validation over201 company records:201structurally valid, zero eligible attractive. This does not verify factual claims, current filing coverage or source truth. No ratings or historical decisions were changed. The record count is not a count of completed deep reviews. Scores remain incomplete and quote origins undocumented; agreement between two aggregators is not independent provenance.

## Primary-source checks

Opened actual SEC filings and located these tables again:
* SFM:39weeks ended September27,2026 OCF555,127 USD thousand supports555.1M input. PP&E purchases284,210thousand are separately stated; fiscal weeks must not be relabelled exact calendar quarters. https://www.sec.gov/Archives/edgar/data/1575515/000157551526000060/sfm-20260927.htm
* BWXT:September30,2026 cash568,526 USD thousand supports568.5M. Restricted cash is separate, not unrestricted liquidity. https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/bwxt-20260930.htm
* ALRM:September30,2026 cash534,743 USD thousand supports534.7M; restricted cash6,132thousand is separate. This does not establish convert-adjusted valuation or dilution. https://www.sec.gov/Archives/edgar/data/1459200/000145920026000019/alrm-20260930.htm

No repository text or personal details were sent in public requests. These are specific historical-claim checks; latest filing coverage for all201companies was not independently re-established.

## Continuing defects and limits

Screen metadata remains November22:4,404revenuefilers,1,142comparable rows,419preliminarypasses, annual US GAAP USD only. Missing capex and mismatched dates remain exclusions, not zeros. This is not global coverage, current valuation or completed filing reading. Legacy records still require structured revalidation before promotion; none is currently attractive-eligible. Prose calculations are not fully covered by structured arithmetic tests.

Queue progress has not resumed since the saved worker. Prior leader gaps remain; repeated EXEL submissions polling did not close the ruling gap. An old December3event reference is now past and must be researched afresh before repetition. No external runner logs are available here, so no failed-run cause is asserted. Source access for the sampled filings succeeded.

Benchmark and post-publication references remain pending. Some early research may now exceed30days, but matching post-publication stock/benchmark inputs with consistent dividends/splits are absent, so no paper-performance assessment is warranted. No weights, thresholds or investment model changes.

Rollback reference 9520d3f8f0be80c5ba5db5bd06961543beb955aa: revert this audit commit through a new commit, preserving subsequent shared work. Changes are limited to the freshness utility/tests/workflow and this review/improvements entry. Existing reports and dated decisions remain intact.
