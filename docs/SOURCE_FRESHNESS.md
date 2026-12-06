# Firmware source freshness metadata

Every firmware-target evidence item records an `observed_at` date: the date the cited source was consulted for that record. The optional `source_revision` field records an immutable upstream tag, release, commit, or document revision when one is available.

A null `source_revision` means the cited source did not expose a stable revision identifier in the evidence captured. It must not be replaced with a guessed firmware version or commit.

The observation date is not a claim that the URL was checked for live availability on that date, nor does it imply hardware validation. It records the catalog's evidence-review date. Freshness audits use this date to prioritize review; they do not change a target's compatibility or verification status.

When refreshing a record:
1. Re-open the cited source and confirm it still supports the exact protocol, hardware, and firmware-role claim.
2. Record the current review date in `observed_at`.
3. Record an exact upstream release/tag/commit/document revision in `source_revision` when the source exposes one.
4. Update limitations when the source changes or becomes less specific.
5. Keep hardware verification status unchanged unless a separate, documented hardware test justifies a change.
