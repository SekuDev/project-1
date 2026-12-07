# Pitaka Magnum Opus (build 3.0.1)

A local-first, Filipino-focused financial management PWA. Install from your HTTPS website; no API key, npm build, server-side database, APK or subscription is needed.

## Deploy / update on Netlify

1. Export a backup from the currently installed Pitaka (Settings → Data & backup) before upgrading. Prefer an encrypted backup and retain its passphrase.
2. Extract `Pitaka-Magnum-Opus-Refined-Netlify.zip`. Upload the folder containing `index.html` to the **existing** Pitaka Netlify project's manual deploy area. Publish directory is `.`; no build command. For a new project only, use https://app.netlify.com/drop.
3. Use the same site origin so that the existing browser-profile IndexedDB data remains accessible. Do not clear site storage or uninstall just to update.
4. Launch the installed app while online. In Settings, Check for updates → Apply update when offered; reopen if needed. A new service-worker cache is versioned `pitaka-v3.0.1`. If a regular browser visitor sees the landing page, follow the Android/iOS/desktop installation instructions and launch the installed icon.
5. Verify records, select options, gestures, and offline operation on the physical phone after the first online load. Make sure installed/offline behavior works before relying on it.

## Magnum Opus maintenance (3.0.1)

- Immediate fully painted page changes instead of moving or fading the entire content surface. Persistent navigation and a short active-tab indicator animation are retained. Large repeated entrance animations and fixed-bar backdrop blur are disabled to reduce mobile compositor load.
- Header swipes and secondary-screen edge-back gestures commit only at completion; canceled or interrupted gestures clear their state. Same-tab taps reuse existing content. Dialog focus and dismissal overlays are cleaned up before route changes.
- Public copy reviewed; no em dash characters or explicit AI branding in distributed source files. The hello animation, custom controls, installation gate, manifest identity and all financial modules are retained.
- See tests/navigation_browser.py for rapid navigation and interrupted gesture regression checks. Physical-device confirmation remains necessary.

## Magnum Opus upgrade

- 140 dedicated calculators in 13 categories (80 new). The existing 40 Academy lessons are complemented by 100 numerical practice cases generated from the calculator catalog. Cases use fixed example inputs, three choices, formula feedback, completion and accuracy history, and topic/unfinished filters.
- Business Pro: up to 300 products, 2,000 stock movement records and 500 internal invoice records. Stock cost/retail valuation, reorder alerts, quantity changes, partial collections, overdue/open/paid filters, cancellation of unpaid records, CSV and text exports. The workspace is a standalone operational tracker, not a tax-invoice system or full accounting suite. No automatic ledger posting; record actual transactions separately.
- Decision Studio: up to 200 saved two-option cost comparisons with workspace separation, cost difference, notes, selected/deferred status and editing/removal.
- Customizable four-tool shortcut dock. Refined glass materials, new feature banners, extended 4.8-second welcome reveal plus 0.5-second exit (normal cold launch, excluding slower startup); reduced motion and skip preference retained. Public website refreshed, with an interactive three-screen preview, new feature sections, install gate and transparent privacy disclosure.
- See MAGNUM-REGISTER.md for a counted inventory of new implementations and improvements. The 100 exercises are generated from existing formulas, not 100 independent engines. All calculations are estimates, not filing software or recommendations.

## Retained Signature 2.0 upgrade

- 60 dedicated calculators in five categories, including Philippine tax, payroll estimates with manual deductions, VAT, business, planning and investment math. Separate quick arithmetic keypad. Search, category filters, favorites, saved history, copy and text export. Explicit assumptions and method for each tool. No ledger writes from calculator results.
- Original hand-lettered hello startup sequence, new translucent controls, optional solid surfaces, reduced motion, edge-back gestures, touch preview, optional haptics and welcome replay. CSS glass approximations, not native iOS system material.
- Account-specific journal activity and confirmed reconciliation using balanced equity adjustments. Does not transfer funds or replace missing transaction records.
- 20 additional Academy lessons; 40 total. New tax rules are estimates reviewed 4 December 2026. No automatic statutory contribution schedule or tax filing.
- See RELEASE-NOTES.md for sources and decisions, INTEGRATION-REGISTER.md for the 100-item inventory, and tests/results.txt for actual test output.

## Retained Signature foundation

- Refreshed green/ivory design and dark mode: layered surfaces, richer header and balance cards, floating persistent navigation, custom controls, animated selection indicators, button feedback, sheet transitions, touch header swipe and drag-to-dismiss. Reduced motion remains available. Native date inputs and the OS keyboard are retained.
- Custom option pickers across app forms, including seven account-type options with icons/descriptions, selection state, keyboard navigation and escape dismissal. Original form values are retained for validation. Account accent colors can be set or edited without affecting ledger amounts.
- First-run experience preference, six-topic guided walkthrough, replayable Getting started screen and progress-linked setup checklist for accounts, transactions, budgets, goals and bills. Demo mode remains fictional. Dashboard widget visibility is customizable. Upcoming bills use a horizontally scrollable preview.
- Transactions support optional merchant/payee, tag and note fields, searchable descriptions and metadata, CSV export and backup persistence. The original balanced journal and integer-centavo model remain unchanged.
- Monthly review compares recorded income, expenses and category spending with the prior month. Spending Watch flags categories at least 50% and PHP 500 above their three-month historical recorded average, when each prior month has recorded expenses. It is not fraud detection; incomplete data can distort results.
- Financial Digital Twin supports up to three dated life events with cumulative income/expense changes and one-time costs, baseline/stress paths, inflation-adjusted projections and 400 seeded stochastic paths. The legacy single-event plan is still valid. Chart range controls support inspection of selected values. All scenarios are hypothetical.
- Academy includes 40 lessons and quizzes with saved progress, including account basics, credit card repayment, remittances, scam awareness and financial planning. Previously completed lessons remain valid.
- Earlier functionality retained: accounts/transactions/transfers, personal and business ledgers, budgets, savings, bills, debt repayment, wealth tracking, Financial Radar, Money DNA, Money Universe, Autopilot recurring templates, Cashflow Navigator, nine calculators including Time Machine and Parallel Universes, feature search, privacy masking, offline shell, backups and update controls.
- Installation-first landing page remains enforced in the normal UI through standalone-mode detection, not a security boundary. The manifest ID and IndexedDB name/schema remain unchanged. The app adds optional preference and metadata fields and accepts old backups. Future rollback into older versions may reject new lesson IDs or omit new metadata, so keep a pre-update backup.

## Important limitations

Pitaka records, teaches and simulates finance; it does not hold funds, execute real transfers or connect to banks. Live browser storage is not encrypted. Privacy mode is display masking only. Encrypted backup exports use Web Crypto AES-256-GCM and PBKDF2-SHA256 (600,000 rounds); there is no passphrase recovery. Plain backups and CSV are unencrypted. Use a trusted device and protect backups. Financial models use assumptions, not guaranteed results or individualized investment advice. Forecasts may double-count bills if users include them again in living costs; cashflow forecasts require user-entered assumptions. Autopilot records occurrences only after explicit user confirmation. No receipt OCR/attachment storage, split ledger entries, archived-account feature, cloud sync, biometric authentication, regulated banking, full inventory/invoicing suite, or Android APK is implemented. No independent security or accessibility audit or physical-phone performance testing has been performed.

## Development and verification

Static ES modules: `engine.js` (ledger and analytics), `planning.js` (scenario and cashflow models), `storage.js` (IndexedDB), `app.js` (application), `style.css` (visual system), `landing.js` and `landing.css` (install-first website), `sw.js` (cache and update lifecycle). See `VISION.md` for future direction.

Run all `tests/*.test.mjs` with Node 22+ (`for f in tests/*.test.mjs; do node "$f" || exit 1; done`). Use Python + Playwright + Chromium for `tests/isolated_browser.py`, `tests/landing_browser.py` and `tests/browser_test.py`. Isolated UI tests use real HTML/CSS with mocked storage, simulated gestures and install events. They do not establish actual HTTPS IndexedDB, service-worker or installation behavior. See `tests/results.txt` for the executed results. No live site was deployed by this release.

## Transfer Design Lab (3.0.2)

Open Money > Transfer design lab or Explore > Transfer design lab. This is a non-payment UI prototype for a future payment product, not a real transfer service. Edit fictional names, account digits, destination, sample amount, illustrative fee and note, review the totals, then simulate the flow. The preview receipt always displays explicit demo markings and does not include a valid transaction reference, share or receipt export. No payment API, bank lookup, account verification, journal entry, backup data or storage write is involved. Sample details are in memory and reset when leaving the screen. Use fictional data only. Existing recorded transfers between manually tracked accounts are unchanged. A future production transfer feature requires a regulated payment integration, security review and server-authoritative verified payment confirmations.

The additional `tests/transfer_browser.py` uses an isolated Chromium document with mocked storage; run it with Playwright and Chromium. Device installation, actual service-worker updates and offline persistence remain to be verified on the deployed site. `tests/transfer-results.txt` records checks for this patch.

## Receipt Design Studio (3.0.3)
Open Money or Explore > Transfer lab > Receipt design studio. This separate visual playground uses fixed fictional example names, masked demo digits, illustrative amounts, a sandbox method, and no payment reference. Five preset palettes, two custom colors, light/dark, three header styles, three symbol shapes, three corner treatments, two row densities and two type styles can be adjusted independently. Color contrast for solid accent and banner text is calculated automatically. Changes update the preview element without rerendering the application; mobile Appearance/Preview buttons jump between the panels. Reset returns to the forest palette. Design preferences are session-only and reset when leaving the transfer lab. The original transfer simulation remains separate. All preview warning bands, the stamp and watermark are fixed and not affected by palette settings. No share/export button, payment integration, transaction reference generation or actual ledger changes are included. Use fictional data only.

Tests: `python tests/receipt_studio_browser.py` exercises live preview, fixed data, all control groups, persistent warnings, original flow, four viewport widths and unchanged ledger with mocked storage. Real-device installation and offline updates remain unverified in this environment.
