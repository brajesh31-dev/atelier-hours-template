# Planner model and interaction contracts

The local planner is a pure scheduling model and an accessible DOM enhancement. It deliberately excludes real appointments, capacity rules, users, live timezones, prices, seats, email, payment, registration and external data.

## Clock intervals

Each model session is a half-open interval `[start,end)` on one exact model day. Convert strict HH:MM fields to minutes from midnight. Time 23:59 is valid; 24:00, 12:60 or ambiguous partial values are not. Start must be before end.

Two intervals overlap exactly when:

```text
same model date
AND first.start < second.end
AND second.start < first.end
```

Touching endpoints are allowed. Different model days are independent. No cross-midnight or timezone conversion is supported.

For the sample Friday:
- 10:00–11:30 Paper Rhythm
- 11:00–12:15 Colour Index
- 11:30–12:45 Fold Study

Paper Rhythm overlaps Colour Index. Choosing the latter after the former is rejected without mutating the selection. Fold Study touches the first endpoint and is compatible. Combining the first and third gives 165 minutes or 2h 45m.

## Model API

| Export | Contract |
|---|---|
| minutes(value) | Strict HH:MM → integer clock minutes; throws on invalid |
| overlap(a,b) | Boolean same-date interval overlap |
| validateSessions(list) | Map of unique session IDs; rejects malformed clock/duplicate IDs |
| sortSessions(list) | Returns sorted copy by date, start, then ID |
| normaliseSelection(value,lookup) | Validates stored array, discards unknown/duplicate/conflicting IDs, returns IDs + discarded count |
| toggleSession(ids,id,lookup) | Returns copied selection and explicit kind added/removed/conflict/invalid |
| totalMinutes(ids,lookup) | Sums selected interval lengths |
| durationLabel(n) | Displays hours and zero-padded minutes |

The pure model does not read the DOM, network or browser storage. Selection is always an array of valid model IDs.

```mermaid
flowchart LR
    A["Selected IDs"] --> B["Known session map"]
    C["Requested session"] --> B
    B --> D{"Already selected?"}
    D -- yes --> E["Remove"]
    D -- no --> F{"Same-day overlap?"}
    F -- yes --> G["Reject; preserve IDs"]
    F -- no --> H["Add and sort"]
    E --> I["Count and duration"]
    H --> I
    I --> J["Local storage"]
```

## DOM behavior

All sample-session buttons are native and have a pressed state. A successful change updates every same-session button visible on the page, the agenda count and duration. A conflicting selection leaves the existing list and pressed states untouched and names both intervals in the local status region. Remove actions on the agenda page restore focus to a remaining remove button or the empty-state link.

Schedule filters intersect search, date, discipline and level, with an announced count. A day heading is hidden only when every session in the group is filtered out. The empty state is an explicit reset action.

## Local storage

The only key is `atelier-hours-agenda-v1`. It contains a JSON array of example session IDs, not contact data. On startup, the model normalises this array and rewrites corrupted or outdated choices when possible. Different browser tabs receive a storage event and rebuild their selection, without trusting invalid values.

If storage access fails, the app still maintains an in-memory selection on the current page; the status warns that persistence is unavailable. It never switches to a backend or submits a form.

The application does not use real clock availability, calendar import/export, contact information or external booking. A real production integration requires a separate design and privacy/security review.
