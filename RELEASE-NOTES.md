# Magnum Opus release addendum

Build 3.0.0 adds 80 calculators, 100 generated numerical practice exercises, business operations, decision comparisons, configurable shortcuts, extended welcome animation and a redesigned public site. Existing Philippine tax formulas and their prior sources are unchanged. No live rates, bank access, OCR, cloud, automatic ledger posting from business records, or native APK. See MAGNUM-REGISTER.md and tests/results.txt.

# Pitaka Signature 2.0

Public edition: Signature 2.0. Internal build: 2.1.0. The installed application ID, start URL, scope, IndexedDB database name and financial schema remain unchanged. This is a local-first finance and planning app, not a bank or payment processor.

## Product benchmarking and design choices

Reviewed 4 December 2026. The references informed requirements, not copied layouts, code or assets.

- YNAB features and remodel: accessible goals, loan planning, clear priorities and a quick transaction workflow. Pitaka retains goal tracking and budgeting and adds searchable decision tools. https://www.ynab.com/features and https://www.ynab.com/whats-new/the-great-ynab-remodel
- Wallet by BudgetBakers: connected financial overview and plans; Pitaka retains a shared ledger and adds per-account activity and explicit reconciliation. https://support.budgetbakers.com/hc/en-us/articles/12212428113810-What-is-the-Wallet-app
- Monarch overview and reviews: financial reporting, net worth and easy navigation. Pitaka retains local financial analytics and monthly review, not bank sync. https://www.cnbc.com/select/best-budgeting-apps/ and https://www.nerdwallet.com/finance/learn/best-budget-apps%5D
- Maya and GCash: simple entry to financial tools, goal visibility and educational resources. Pitaka does not replicate regulated wallets or their services. https://www.maya.ph/stories/5-practical-ways-to-make-saving-money-feel-effortless and https://gcash.com/terms-and-conditions/pera-coach
- Apple Human Interface Guidelines: translucent materials and purposeful motion with accessibility accommodations. Pitaka uses CSS translucent navigation and custom surfaces, not native Liquid Glass. https://developer.apple.com/design/human-interface-guidelines/materials and https://developer.apple.com/design/human-interface-guidelines/motion
- Apple Calculator and BA Financial Calculator Plus: clear calculations, accessible inputs, history and guided formulas. Pitaka now has a dedicated calculator catalog and a basic arithmetic keypad. https://support.apple.com/en-ge/guide/iphone/iph6a38eb783/ios and https://apps.apple.com/us/app/ba-financial-calculator-plus/id1146278871

No comparative usability trial was performed. Superiority over existing products is a product ambition, not an established result.

## Tax and calculation references

- RA 10963, Section 24, effective graduated individual rates from 1 January 2023 and optional 8% treatment: https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/80559
- BIR tax information, classifications and tax code: https://www.bir.gov.ph/tax-info-details and https://www.bir.gov.ph/tax-guide-PH-taxation
- Ordinary percentage tax: https://efps.bir.gov.ph/efps-war/EFPSWeb_war/help/help2551.html and https://www.bir.gov.ph/percentage-tax
- Individual taxation, recent cross-check (October 2026): https://kpmg.com/ph/en/services/tax/taxation-of-individuals.html
- DOLE 13th-month basic-salary formula and coverage: https://dole.gov.ph/news/dole-clarifies-13th-month-pay-rules-ensures-workers-receive-rightful-benefits/

Tax tools estimate ordinary situations under explicit inputs; they are not statutory filing software. Monthly tax is an annualized estimate, not the BIR withholding schedule. Take-home pay uses user-entered verified deductions; no SSS, PhilHealth or Pag-IBIG schedules are hardcoded. The 8% tools require eligibility and valid election, and enforce the modeled threshold; they do not establish eligibility. Verify the current law for real filing, especially changes after this review. The calculator engine uses ordinary numerical math and display rounding; posted ledger amounts remain integer centavos.

## Release decisions

- Start from the previous functional 2.0.0 app, not a replacement mockup. Internal version 2.1.0 avoids reusing an earlier service-worker cache; users see Signature 2.0 in Settings.
- Preserve installed-only access via standalone detection and original browser storage identity. Native date input and keyboard remain system-controlled. New preferences and calculation history are optional compatible fields.
- Use an original hand-lettered SVG opening, CSS translucency and restrained animation rather than imitation of a proprietary OS interface. Cold starts use a short reveal; resuming an existing running PWA may not replay it. Solid surfaces and reduced motion are offered.
- 60 structured calculators plus a separate arithmetic keypad, 20 added learning topics, and 20 interface/workflow improvements form the 100-item integration ledger. Several calculators provide new access to math previously found inside the Future Lab, rather than entirely novel algorithms.
- Calculation history is stored only on explicit Save, is limited to 50 records, is included in backups, and is not live-encrypted. Calculator reports are plain text; turn off privacy masking to copy/export. Calculator operations do not post journal entries. Reconciliation requires confirmation and uses balanced equity postings rather than income/expense.
- Local browser data is still unencrypted. Receipt OCR, full inventory/invoicing, bank connections, automatic statutory payroll schedules, cloud sync and native APK remain future work. No independent security audit, production financial certification or physical-device frame-rate test has been performed.
