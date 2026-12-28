# Wix CMS collections (schema only, no customer data)

The data lives in Wix. Collections the code uses: Industries, Leads, FleetReports, Accounts, AccountActivity,
PortalUsers, VehicleLibrary, MileageLog, WarrantyTerms, ReportQuestions (see CLAUDE.md for the table).

`Leads` (created 2026-12-28): TEXT fields form, name, company, phone, email, vehicleCount, timing, changing,
preference, vehicle, mileage, annualMiles, payoff, page, utm; DATETIME submittedAt.
Permissions: insert ANYONE; read/update/remove ADMIN. A Wix Automation on new Leads items emails Luke.

## Velo code deploy
Velo page and backend code is not served from GitHub Pages. Generated copies are in `wix-code/` and
`pages/page-code-site.js`. Paste into the Wix editor Code panel (or connect the Wix GitHub integration in the
editor) and publish. Only the hosted embeds (`docs/`) deploy automatically from this repo.
