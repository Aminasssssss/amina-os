# 0010. GitHub Actions for tests, FTP deploy only after tests pass

Date: 2026-12-06 · Status: Accepted

## Context
The hosting accepts only FTP or the web file manager. Uploading by hand is easy to get wrong (an old file left behind, the wrong folder, a build without the public URL).

## Decision
`.github/workflows/ci.yml` builds, lints and tests every push and pull request. `.github/workflows/deploy.yml` runs only for a version tag or by hand: it builds with the public URL, runs the full test suite on that exact build, uploads `dist/` with FTP-Deploy-Action, and then runs `tests/deployed_check.py` against the live site. FTP login data is stored only as repository secrets.

## Consequences
- Plus: nothing reaches the live site without passing the tests; every release is linked to a commit and a tag.
- Minus: InfinityFree supports plain FTP only, so the password travels unencrypted during upload. The manual upload through the HTTPS file manager stays available, and the FTP password is used for nothing else.
