# Task for Claude Code: publish and launch TSIS #01 (amina.os)

You run on Amina's Mac (macOS Ventura, Apple M2). The repository is in `~/Downloads/amina-os` (unzipped, it already has a `.git` folder with the full history). Read `AGENTS.md` first and follow it.

## Rules
- Never force-push. Never rewrite existing commits. Never delete files outside this repository.
- Never print, store or commit passwords or tokens. If `gh` is not logged in, stop and ask Amina to run `gh auth login`.
- Do not change the website text or design. Only the steps below. If a test fails, show the output and stop; do not "fix" by editing tests.
- Do not write the reflection (docs/08 section 4). Amina writes it.
- After each step, print what you did and the result.

## Step 1. Tools
```bash
cd ~/Downloads/amina-os
git --version && gh --version && python3 --version && node --version
gh auth status
pip3 install --user -r requirements.txt markdown   # if pip refuses (Homebrew Python), add --break-system-packages
python3 -m playwright install chromium
npm ci
```

## Step 2. Local build and tests
```bash
python3 tools/build.py
npm run lint
npm test 2>&1 | tee docs/evidence/test_run_mac.txt
```
Expected: lint clean, Node tests `# fail 0`, Python tests OK. Show the last 5 lines.

## Step 3. GitHub repository
```bash
gh repo create amina-os --public --source . --remote origin --push
```
If the name exists, use `amina-os-tsis`. Print the repository URL.
Then wait about 3 minutes and run `gh run list --limit 3`: the `ci` workflow (build, lint, tests on GitHub) must be green. If it is red, show `gh run view --log-failed` and stop. Do not set any FTP secrets; Amina uploads by hand for v1.0.0.

## Step 4. Build the release for InfinityFree
Ask Amina for the HTTPS subdomain she created (for example `https://aminaz.free.nf`). Then:
```bash
python3 tools/build.py --base-url https://SUBDOMAIN
cd dist && zip -r ../release.zip . -x '.DS_Store' && cd ..
unzip -l release.zip | head -20
```
Check that `.htaccess` and `index.html` are at the top level of the zip. Tell Amina to upload `release.zip` in InfinityFree File Manager → `htdocs` → **Upload & Unzip**, and to tell you when it is done. Wait.

## Step 5. Launch checks on the live site
```bash
python3 tests/deployed_check.py https://SUBDOMAIN
AMINA_BASE_URL=https://SUBDOMAIN python3 -m unittest discover -s tests -p "test_browser.py" -v 2>&1 | tee docs/evidence/test_run_deployed.txt
```
If L-01..L-08 fail, show which and stop. In the browser tests on the live site, T16 (JavaScript off) can fail because the host shows a JavaScript cookie check to the first request; if only T16 fails for that reason, record it and continue. If the site shows "500 Internal Server Error", tell Amina to delete the `<IfModule mod_headers.c>` block from `htdocs/.htaccess` in File Manager, then run the checks again and add one line about it to `docs/08_deployment.md` section 3.

## Step 6. Record the launch
1. In `docs/report_meta.json` set `"url"` to the subdomain and `"repo"` to the GitHub URL. Check that `docs/report_meta.local.json` exists (it holds the student ID for the PDF title pages, is git-ignored and must never be committed); if it is missing, ask Amina for the ID and create it as `{"student_id": "..."}`.
2. In `docs/08_deployment.md` section 2 fill: Public URL, Launch date (today), Deployed checks result. For "Final commit" write "the v1.0.0 tag (hash printed on the report title page and in 04_Demo.txt)".
3. Append to `docs/ai_evidence.md` under "E9": this task text (exact, as a quoted block) and your final summary of what you did (exact).
4. Commit:
```bash
git add -A
git commit -m "Record launch on InfinityFree: deployed checks, launch record"
git tag -a v1.0.0 -m "TSIS #01 release"
git push && git push --tags
```

## Step 7. Submission files
```bash
python3 tools/build_report.py
ls -la submission/
open submission/
```
This makes `submission/01_Report.pdf`, `submission/03_AI_Evidence.pdf` and `submission/04_Demo.txt`. Also write `submission/02_Repository.txt` with one line: the GitHub URL. Tell Amina the files are ready. STOP.
