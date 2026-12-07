# Verification scope

- Paper: all 30 pages of extracted text read through EOF; figure pages 24–26 visually inspected.
- Exact arithmetic: all 414 saved comparisons, 8 corners, 32 coalition values and 24 permutations per game checked independently. Planted arithmetic and missing-case corruptions rejected.
- Reproduction: fresh-directory same-environment run produced byte-identical audit JSON. No fresh operating environment claimed.
- JavaScript syntax check passed.
- Actual Chrome interactions: additive/squared toggle, rectangle inputs, invalid negative input and recovery, reset, three tabs, arrow-key tab navigation, case-type filter, selected case 408, both research disclosures.
- Real witness and selected-case downloads match saved content and full-audit SHA-256. The first download-event wait timed out; the actual files were subsequently found and validated. This observation is preserved.
- HTTP 503 and malformed audit JSON both showed the error state, then recovered to all 414 options after Try again.
- 1440px desktop and 390px phone inspected and captured; no page-wide overflow at these sizes. Mobile clipped tabs were repaired and rechecked.
- Axe 4.11: first run found one contrast violation and one incomplete ARIA check. Both repaired. Final witness, case browser and expanded argument each have zero violations and zero incomplete checks, scoped to the application frame and excluding injected browser extensions.
- Six declared palette combinations were measured for the initial palette; final palette additionally passed the release-view axe checks. This does not claim every possible rendered combination was manually inspected.
- Visible focus CSS and keyboard tab-arrow behavior checked; a full keyboard-only walkthrough remains pending.
- Reduced-motion fallback exists in CSS; actual OS reduced-motion emulation remains untested.
- Native zoom shortcuts did not change the observed viewport or device pixel ratio. Actual 200% browser zoom is unverified, not passed.
- Spoken screen reader and external usability study: not performed.
- First official PageSpeed Insights API attempts returned HTTP429 for mobile and desktop; no performance score is available.
- Initial deployment at 2a185e9 passed on CI attempt2 after enabling Pages. All8 actual artifact/local/hosted files matched. Hosted calculator, case408 and real export were checked. Direct #sources loading initially failed and was repaired; the repair requires a fresh deployment check.
- Sent/existing-thread checks and final outreach draft: pending; no send authorized.
