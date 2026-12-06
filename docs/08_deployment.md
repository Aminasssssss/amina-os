# T8. Deployment, launch evidence and reflection

## 1. Deployment steps (InfinityFree, free plan)

1. Sign up at https://www.infinityfree.com (free). Do not buy any host or domain.
2. **Create Account** → choose a free subdomain, for example `aminaz.free.nf` (a name-based subdomain; a subdomain made from the student ID would publish the ID).
3. Wait until the account is **Active**.
4. HTTPS: InfinityFree free subdomains no longer accept custom SSL certificates; they are covered automatically by the host's system-wide certificate (message shown on the SSL Certificates page on 6 Dec 2026). Open `https://<subdomain>` to confirm the lock icon.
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
| Public URL (HTTPS) | https://aminas.freedev.app |
| Final commit | the v1.0.0 tag (hash printed on the report title page and in 04_Demo.txt) |
| Release tag | v1.0.0 |
| Launch date | 6 December 2026 |
| Deployed checks | L-01 to L-08 all PASS, see `docs/evidence/deployed_check.md`. Browser tests on the live site: 27 of 30 passed, see `docs/evidence/test_run_deployed.txt`. The three that failed (T08, T16, T17) are all the host cookie check described in section 3, not site defects. |
| Screenshots | `docs/evidence/deployed/*.png` (kk, ru, en, ko at 1280 and 390 px) |

## 3. Hosting limitations

- Free InfinityFree accounts show a JavaScript cookie check to non-browser clients, so `curl` cannot test the site; tests use a real browser.
- The same cookie check also answers the very first request of a fresh browser profile with its own page (status 200) and then reloads the address with `?i=1`, which drops any `#section` in the link. On the live site this makes three browser tests fail: T16 (no JavaScript, the check cannot run at all), T17 (the first unknown address answers 200 instead of 404) and T08 (the lost `#projects` fragment). Repeating each request in the same browser gives the correct result: a real 404 page with four languages, and the language switch landing on `/ru/index.html#projects`. The local runs of the same tests all pass.
- Free plans can be slow at peak times and have daily hit limits; the site has no server code and works as plain files.
- Some `.htaccess` directives may be ignored on free plans; the CSP is also set in a `<meta>` tag on every page, so the main protection does not depend on headers. `frame-ancestors` (anti-clickjacking) works only as a header.
- No custom domain (allowed by the task; not bought).
- The HTTPS certificate is the host's system-wide certificate for free subdomains; the site owner cannot replace or manage it.
- Plain FTP only (no FTPS/SFTP on the free plan), so the automatic deploy sends the FTP password unencrypted; the FTP account is used for nothing else, and the HTTPS file manager remains the default way to upload.
- Lighthouse scores measured locally (`docs/evidence/lighthouse/scores.md`) are an upper bound; the live host is slower and adds a cookie check on the first visit.
- Email from the contact form relies on the visitor's mail app (design decision DD-03).

## 4. Reflection (400 to 600 words, written by Amina)

I had to create this portfolio myself, because employers and everyone else look at my portfolio. I liked this task very much, because I made it for myself and for my future. It belongs only to me and tells everything about me.

The difficult part was to put my whole life into one place, to say everything and to correct the AI. It was also hard to choose my own style and design, so that the site is remembered at once, shows what kind of person I am and reveals who I am. At first the AI did not quite understand my aesthetic, so I sent it references to show the style and the genre I wanted.

I learned to deploy a website on InfinityFree; I did not know that this can be done there for free. I also learned to work with AI to make my tasks easier. It helped me a lot with everything, but I controlled the style and the decisions about what the site should be, because it speaks about me. I liked that we really created something of our own, something that will be useful in the future to show to companies, so that they can learn about me at once.

About privacy: our teacher told us several times in lectures, and I think it is really important not to reveal private or sensitive information about other people or about myself, because this is a public website. In my case I had to ask several people for their consent. I also understood that testing is needed to follow the rules; in my case the rules were about privacy.

Asylzhan gave good feedback: she said everything was fine and she liked it. She even told me to start making websites for other people and sell them, as a real profession.

What I would do differently: I think more animations and similar features could be added, because there are great new tools now, such as Claude Design and Higgsfield. But for that I would need a paid AI plan, and mine was free. I worked on the project in the chat for a very long time and watched the usage limits so that I could continue the conversation and the project. That is why it took so long.

This website shows my personality well, and of course my hard skills, so that people can know me better and invite me to great jobs and other opportunities.
