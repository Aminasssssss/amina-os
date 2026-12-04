# Defect log

Defects found while building and testing the TSIS #01 version. Each row links the defect to how it was found and how it was fixed.

| ID | Found by | Defect | Fix | Verified by |
|---|---|---|---|---|
| D-01 | Visual check of the first build (Playwright full-page screenshot, desktop) | The email "copy" button showed `<built-in method copy of dict object ...>`: the template key `ui.copy` collided with the Python dict method `copy` in Jinja2. | Renamed the key to `ui.copy_label` in all three language files and the template. | Screenshot after rebuild; test T-08 (no raw Python or template text in pages). |
| D-02 | Same screenshot | Olympiad tickets showed a large empty white box. The ticket note used the class `tn`, which is also the class of the then/now photo frame, so it received a 3:5 white frame style. The bug already existed in the prototype. | Renamed the ticket class to `tk-n`. | Screenshot after rebuild. |
| D-03 | Same screenshot | Passenger name on the boarding pass broke into two lines ("ZHUMATAYEVA/AMI" + "NA"). | The passenger field now spans both columns. | Screenshot after rebuild. |
