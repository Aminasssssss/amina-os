# T8. Deployment, launch evidence and reflection

## 1. Deployment steps (InfinityFree, free plan)

1. Sign up at https://www.infinityfree.com (free). Do not buy any host or domain.
2. **Create Account** → choose a free subdomain, for example `aminaz.free.nf` (or `[student-id].freedev.app`; the student ID in a subdomain is allowed by the teacher's example, but a name-based subdomain avoids publishing the ID).
3. Wait until the account is **Active**.
4. **SSL Certificates** → request the free certificate for the subdomain → install it. Open `https://<subdomain>` to confirm the lock icon.
5. On the computer: `python3 tools/build.py --base-url https://<subdomain>` and make `release.zip` from the contents of `dist/` (the zip must contain `index.html`, `.htaccess`, `manifest.webmanifest`, `kk/`, `ru/`, `en/`, `ko/`, `assets/`, `media/`, `icons/` at its top level).
6. **File Manager** → open `htdocs` → delete the default `index2.html` → **Upload & Unzip** `release.zip` (or upload the files one folder at a time). Check that `.htaccess` is in `htdocs`.
7. Open `https://<subdomain>/` in a private window. If you see "500 Internal Server Error", delete the `<IfModule mod_headers.c>` block from `.htaccess` (risk R-03) and record it in the hosting limitations.
8. Run `python3 tests/deployed_check.py https://<subdomain>` and `AMINA_BASE_URL=https://<subdomain> python3 -m unittest discover -s tests -p "test_browser.py" -v`. Save the output.
9. Tag the release: `git tag -a v1.0.0 -m "TSIS #01 release"` and `git push --tags`.

### Automatic deployment (GitHub Actions, optional)

After the first manual upload works, later releases can go through `.github/workflows/deploy.yml` (ADR 0010):

1. GitHub repository → **Settings → Secrets and variables → Actions**.
2. Secrets: `FTP_SERVER` (from the InfinityFree **FTP Details** page, for example `ftpupload.net`), `FTP_USERNAME`, `FTP_PASSWORD`. Variable: `SITE_URL` (for example `https://aminaz.free.nf`).
3. Push a version tag (`git tag -a v1.1.0 -m "..." && git push --tags`) or start the workflow by hand in the **Actions** tab.
4. The workflow builds with the public URL, runs lint and all tests on that exact build, uploads `dist/` to `/htdocs/`, then runs `tests/deployed_check.py` against the live site. If any step fails, nothing (or nothing more) is uploaded.

`ci.yml` runs build, lint and tests on every push and pull request, so the green check on a commit shows it is safe to release.

## 2. Launch record (filled after deployment)

| Item | Value |
|---|---|
| Public URL (HTTPS) | |
| Final commit | |
| Release tag | v1.0.0 |
| Launch date | |
| Deployed checks | `docs/evidence/deployed_check.md` |
| Screenshots | `docs/evidence/deployed/*.png` (kk, ru, en, ko at 1280 and 390 px) |

## 3. Hosting limitations

- Free InfinityFree accounts show a JavaScript cookie check to non-browser clients, so `curl` cannot test the site; tests use a real browser.
- Free plans can be slow at peak times and have daily hit limits; the site has no server code and works as plain files.
- Some `.htaccess` directives may be ignored on free plans; the CSP is also set in a `<meta>` tag on every page, so the main protection does not depend on headers. `frame-ancestors` (anti-clickjacking) works only as a header.
- No custom domain (allowed by the task; not bought).
- Plain FTP only (no FTPS/SFTP on the free plan), so the automatic deploy sends the FTP password unencrypted; the FTP account is used for nothing else, and the HTTPS file manager remains the default way to upload.
- Lighthouse scores measured locally (`docs/evidence/lighthouse/scores.md`) are an upper bound; the live host is slower and adds a cookie check on the first visit.
- Email from the contact form relies on the visitor's mail app (design decision DD-03).

## 4. Reflection (400 to 600 words, written by Amina)

(Amina writes this part in her own words. Points to cover: what changed from the first prompt to the launch, what you checked yourself, what is still limited, what you would improve next.)
