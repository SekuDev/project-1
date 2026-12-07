# Pitaka · Product charter

## Mission
Make financial knowledge and planning understandable, actionable, and accessible. Pitaka is a financial operating system, not a custodial wallet. Design for a Filipino-first audience, beginning with PHP, offline usage and affordable Android hardware, with global expansion later.

## Principles
- Financial truth before visual polish: ledger invariants, exact centavos for posted money, clear assumptions, no false guarantees.
- Sophisticated engines, approachable interfaces: progressive disclosure, clear labels, original emerald/ivory design, fast persistent navigation, accessible controls and reduced motion.
- Local-first privacy; never imply that a privacy overlay encrypts data. Independently validate storage, backup, security and data migration before broad release.
- Connected systems over isolated gimmicks: one financial core, separate workspaces, shared data and consistent workflows.
- No unfinished controls pretending to be functional; new functionality must be tested, not only illustrated.

## Product pillars
Money (ledger, budgets, goals, bills, debt), Wealth (assets, liabilities, portfolio planning), Intelligence (Money DNA, Financial Radar, explainable insights), Future (Time Machine, Digital Twin, alternate futures), Studio (decision modeling, true cost, stress tests, allocation), Business (separate books, future invoicing/inventory), Academy (learning and practice), Shield (privacy and data integrity).

## Roadmap
1. Foundation (this release): working PWA shell, local ledger, management screens, insights, calculators, learning and backup. Browser/device validation is still needed.
2. Reliability & mobile polish: test installed app on real phones, keyboard and screen reader review, contrast and motion checks, storage persistence, migrations, import edge cases, long-ledger performance, enhanced charts and gestures.
3. Intelligence depth: recurring schedules, configurable forecast assumptions and cash-flow scenarios, historical comparison, robust classification and alerts with explanations, reconciliation, multi-period budget rollover, customizable dashboards.
4. Financial digital twin: linked life events, scenario branches with time-varying income/expenses, sensitivity analysis and Monte Carlo, interactive financial network, decision comparisons, goal optimization. Test models against reference cases.
5. Wealth & business depth: lots and holdings, benchmark and returns analytics, assets/liabilities revaluation, cash vs accrual, invoices and inventory, verified regional calculators. Use licensed/maintained data for current prices and statutory rates.
6. Protection and connectivity: encrypted storage/backup with key recovery, threat modeling, optional authenticated cloud sync, family permissions, secure receipt processing and notifications. Audit before asserting security.
7. Native Android: Capacitor packaging of the web app, native secure storage/biometrics/widgets as justified, signed APK and compatible update path. Test app signing, migrations, distribution and Play policy before release.

## Launch gates
Validate all calculations, real-device PWA installation, offline startup and writes, update migration, backup round trips, accessible navigation and performance. No bank integration or custody without the required providers, legal and security review. Never present speculative projections as actual future outcomes. Do not claim superiority to GCash, Maya or others without comparative user testing.

## Signature 2.0 milestone
Custom account-type tiles and form controls, richer branded surfaces, six-topic first-run tour, progress-linked setup, dashboard widget visibility, account accents, tagged transaction metadata, Monthly Review, Spending Watch, three-event Digital Twin and expanded Academy are implemented. Priorities next: real-device profiling, accessible controls audit, local-storage security, split ledger entries, attachments with safe local storage, archived accounts, business invoicing/inventory, and carefully designed automation. These are roadmap items, not implemented features. Keep the local-first install-first deployment and balanced ledger as foundational constraints.
