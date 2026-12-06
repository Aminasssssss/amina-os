# Git history cleanup before the first push (6 Dec 2026)

**Why.** The third independent review (the second grading review) found private material in the local git history: the folder `prototype/media/` (imported with the iteration-0 prototype) held the original photos before face blurring, including children and other adults, and the photo-booth strips with friends that were never meant to be published. An early test also contained Amina's student ID and GPA values as search patterns. The repository had not been pushed anywhere, so the history could still be cleaned before anything became public.

**What was done** (with `git filter-repo`, after a full backup of the old history was kept outside the repository):
- every version of every photo in `prototype/media/` was replaced with the reviewed, blurred version used by the site; `src/media/pizza.jpg` (weak blur in an earlier commit) was replaced with the final version;
- `prototype/media/soul-strips.jpg` was removed from all commits;
- the student ID was replaced with `[student ID]` and the GPA values were removed from the old test pattern in all commits.

Author names and commit dates are unchanged; only commit hashes changed. The prototype page may miss the removed photo-booth strip image; that is intended.

**Hashes quoted in the documents** were updated to the new ones:

| Old | New | Commit |
|---|---|---|
| `6cdfa32` | `fbab9ad` | Import amina.os v3 prototype (single-file artifact from the first vibe-coding session) |
| `254f618` | `9508262` | Add Higgsfield SOUL CAMP section with Hixwood demo video |
| `f8bc7f5` | `15dc490` | Add 3D interactions: opening diary, tiled photo poster, standing folders, holo cards |
| `419af3a` | `9fd3e41` | Self-host OFL fonts with Kazakh Cyrillic fallbacks |
| `90e7996` | `497dd4b` | Record defects D-01..D-03 found in the first visual check |
| `2e48bca` | `fbfd044` | Report builder: title page, contents, compressed screenshots |
| `2a6d10e` | `05dbbb3` | Record full test run: 32 tests pass |
| `8ebefda` | `e793149` | Fix WCAG AA color contrast and keyboard access to the film strip (D-04, D-05) |

**Second pass (after the fourth review).** The first pass searched only for the upper-case ID. The fourth review found the ID in lower case inside an example subdomain in an old version of the deployment guide. A second `git filter-repo` pass replaced every case of it, and also turned the placeholder left in the old privacy test into a working ID pattern (`\d{2}[A-Z]\d{6}`), so old commits still run their tests. 

**Third pass (after the fifth review).** The fifth review found that the background faces of café staff and guests in `yellowcafe.jpg` were fairly clear. They were blurred, and the earlier version was replaced in every commit in the same way as in the first pass.

**Fourth pass (after the sixth review).** The sixth review, followed by a check of the 37 non-childhood photos by eye on one contact sheet, found recognisable bystanders in `olive.jpg`, `green.jpg`, `beanie.jpg` and `painting.jpg`. Their faces were blurred and the earlier versions replaced in every commit (D-34).

**Fifth pass (after the seventh review).** A face in the foreground of `soul-stage.jpg` and small faces in `stage.jpg` and `cardigan.jpg` were blurred. A full-size check of all 46 images then found faint reflected faces in `soul-booth.jpg` and a guest's side face in `soul-room.jpg`, which were blurred too. The earlier versions of all five were replaced in every commit (D-36). The hashes above are the ones after all five passes.

**Checks after the cleanup:** no commit contains `soul-strips.jpg`; the first commit's `prototype/media/pizza.jpg` is byte-identical to the blurred `src/media/pizza.jpg`; `git log --all -i -G'<ID>'` finds no commit; test T05 now scans every tracked text file for the ID format in any letter case (D-30); all tests pass.
