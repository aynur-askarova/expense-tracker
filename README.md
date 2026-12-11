# Expense Tracker

## User Stories & Acceptance Criteria
1. **Add Transaction**: As a user, I want to add a new income or expense with an amount and category so that I can track my money.
   - *Acceptance Criteria*: Positive amount and non-empty category store a transaction with a unique ID; non-positive amount or empty category raises `ValueError`.
2. **List Transactions**: As a user, I want to view all recorded transactions so that I can review my activity.
   - *Acceptance Criteria*: Returns recorded transactions in insertion order, or an empty list if none exist.
3. **Calculate Balance**: As a user, I want to calculate my current net balance so that I know how much money remains.
   - *Acceptance Criteria*: Adds income and subtracts expenses accurately.
4. **Filter by Category**: As a user, I want to filter transactions by category so that I can see spending in a specific area.
   - *Acceptance Criteria*: Case-insensitive category match returns matching transactions; non-matching category returns an empty list.
5. **Delete Transaction**: As a user, I want to remove a transaction by ID so that I can fix mistakes.
   - *Acceptance Criteria*: Existing ID removes the item and returns `True`; non-existing ID returns `False`.
