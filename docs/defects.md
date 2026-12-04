# Defect log

Defects found while building and testing the TSIS #01 version. Each row links the defect to how it was found and how it was fixed.

| ID | Found by | Defect | Fix | Verified by |
|---|---|---|---|---|
| D-01 | Visual check of the first build (Playwright full-page screenshot, desktop) | The email "copy" button showed `<built-in method copy of dict object ...>`: the template key `ui.copy` collided with the Python dict method `copy` in Jinja2. | Renamed the key to `ui.copy_label` in all three language files and the template. | Screenshot after rebuild; test T-08 (no raw Python or template text in pages). |
| D-02 | Same screenshot | Olympiad tickets showed a large empty white box. The ticket note used the class `tn`, which is also the class of the then/now photo frame, so it received a 3:5 white frame style. The bug already existed in the prototype. | Renamed the ticket class to `tk-n`. | Screenshot after rebuild. |
| D-03 | Same screenshot | Passenger name on the boarding pass broke into two lines ("ZHUMATAYEVA/AMI" + "NA"). | The passenger field now spans both columns. | Screenshot after rebuild. |
| D-04 | T12 accessibility test (axe-core 4.10.2), first run | 158 color-contrast failures at WCAG AA: hot pink #FF4FA8 text on white (3.02:1), white text on hot pink buttons, grey mailbox labels (2.6:1), pink slogan on lime (2.33:1). | Added `--hot-ink: #C2187A` (5.67:1 on white) for pink text and for buttons with white text; darker greys in the mailbox; slogan color #A0105E (5.94:1 on lime). Decorative large pink on dark backgrounds kept. | T12 passes: 0 serious or critical violations on 11 pages at 1280 px and 390 px. |
| D-05 | Same axe run | The camera-roll film strip becomes a scrollable region in reduced-motion mode but could not be reached with the keyboard. | Added `tabindex="0"`, `role="group"` and a label that points to the section title. | T12 passes. |
| D-06 | T12 first run | axe could not be injected: the page CSP blocked the inline script. This is the CSP working as intended, not a site defect. | Test context uses Playwright `bypass_csp` only for the axe injection. | T12 runs; T05 still checks that pages have no inline scripts. |
| D-07 | T07 first run | `wait_for_function` failed because the CSP forbids `eval`. Test infrastructure issue. | Test polls the section position with `evaluate` instead. | T07 passes. |
