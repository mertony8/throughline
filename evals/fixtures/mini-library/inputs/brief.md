# Northbank Libraries - Renewal reminders

**Product:** Northbank Libraries app (iOS and Android), about 25,000 monthly members. Tabs: Home, Search, Loans, Account.

**Problem.** About 18% of loans go overdue. Members say they "forgot" or "didn't know it was due". Overdue items
block holds for other members.

**Feature.** Members with active loans get a reminder before the due date and can renew from the reminder in one
step when renewal is allowed. Minimum scope:
- A reminder 3 days before due (push or in-app, per the member's settings).
- A loan screen showing due date, whether renewal is possible, and why not when it is not.
- A clear state when an item cannot be renewed because someone else has a hold on it.

**Constraints.** WCAG 2.2 AA. Use the existing tabs. Renewal rules come from the library system and are shown, not
decided, by the app. Do not design staff tools. Fees are out of scope.

**Success.** Overdue loans down by a quarter within three months.

Owner: Priya Halvorsen, product lead. Engineering contact: Tom Okafor.
