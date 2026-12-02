# JSM Global — Website

Source of **jsmglobal.xyz**, the public website for JSM Global's Australian
study and migration apps. This repository is the canonical (live) site;
`jsmglobal-landing` is a legacy snapshot and is not maintained.

Operated by **JSM GLOBAL PTY LTD** (ABN: 42 692 719 789), Brisbane, Australia.
Contact: **support@jsmglobal.xyz**

## Pages

| File | Purpose |
|---|---|
| `index.html` | Homepage / app catalogue |
| `contact.html` | Contact page (email: support@jsmglobal.xyz) |
| `get/index.html` | ACE smart link — redirects phones to the right store, QR code on desktop |
| `ace-privacy.html` | ACE Aus Citizenship — privacy policy |
| `dkt-privacy.html` | Aussie DKT — privacy policy |
| `migration-privacy.html` | MigrateAU — privacy policy (**canonical**) |
| `australia-migration-guide-privacy.html` | MigrateAU — privacy policy (identical copy kept for the legacy URL) |
| `forklift-privacy.html` / `forklift-terms.html` | Forklift Licence Test Prep AU — legal pages |
| `pharmapass-privacy.html` / `pharmapass-terms.html` | PharmaPass AU — legal pages |

## Notes

- Pure static HTML (GitHub Pages, see `CNAME`). No build step, no dependencies.
- `get/index.html` contains a Google Analytics 4 measurement ID. GA4 IDs are
  public by design (they ship in client-side code); its presence is deliberate.
  The Meta Pixel and Apple provider-token slots on that page are inert
  placeholders until real IDs are supplied.
- The QRCode library on `get/index.html` is pinned to cdnjs 1.0.0 with a
  Subresource Integrity hash.
