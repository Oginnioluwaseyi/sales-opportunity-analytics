# Release checklist

- [ ] Reconnect unpackaged workbook to repository CSV and inspect saved XML for personal absolute paths; omit unpackaged definition if not sanitized.
- [ ] Reconnect unpackaged Prep inputs and change output path in both flow formats; inspect saved archives for private metadata or omit affected artifacts from public release.
- [ ] Run Tableau runtime checks in validation-results.md, including packaged flow reproduction.
- [ ] Keep repository private until all confidentiality checks pass.
- [ ] Confirm only synthetic inputs/output and approved screenshots are staged.
- [ ] Review .gitignore: original template ignores /data/raw/; selectively allow only the three verified synthetic CSVs if publishing them.
- [ ] Replace outdated draft docs or remove stale duplicates.
- [ ] Publish to Tableau Public, verify both dashboards, then add actual URL to README.
- [ ] Publish GitHub repository and share LinkedIn announcement.

Documentation package does not alter the original Tableau files or publish anything.
