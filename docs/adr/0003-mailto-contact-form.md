# 0003. Contact form opens the visitor's mail app

Date: 2026-12-04 · Status: Accepted

## Context
TSIS asks for a clear contact method that does not expose unnecessary personal data, and its testing task names forms among the things to check. InfinityFree blocks most outgoing mail from PHP, and a third-party form service would send visitor data to another company and need a privacy agreement.

## Decision
The form validates in the browser (`src/js/form-validate.js`, unit-tested in Node) and then builds a `mailto:` link with the subject and body filled in. No data leaves the visitor's device until they press Send in their own mail app. Without JavaScript the form is hidden and the e-mail address is shown in a scraper-resistant form.

## Consequences
- Plus: no server, no database, no personal data stored, nothing to secure.
- Plus: the validation rules are one small module with unit tests (`npm run test:unit`).
- Minus: a visitor without a mail app must copy the address; the page offers a "copy" button for this.
