# Catalogue editing

The single editable source is `src/catalog.json`. Generated class pages, schedule rows and the local planner's data module all come from the same validated catalogue. Do not directly edit generated HTML.

## Edition and classes

The site fields are brand, edition, intended HTTPS base URL, tagline and introduction. Keep the demo's fictional status clear. A new class needs a unique lowercase hyphenated slug, display number, title, category, level, short summary, specific description, example outcome, materials, accessible alternative and an ordered list of study steps.

```json
{
  "slug": "example-study",
  "number": "07",
  "title": "Example Study",
  "category": "Paper",
  "level": "Intro",
  "summary": "A concise description of a fictional study.",
  "description": "Describe the question and scope.",
  "outcome": "Describe an illustrative output, not a real outcome claim.",
  "materials": "Simple authorised sample materials.",
  "access": "An alternative way to explore the concept.",
  "steps": [
    {"title": "Observe", "text": "Describe one useful decision."},
    {"title": "Compare", "text": "Compare a second example."},
    {"title": "Reflect", "text": "Record what changed."}
  ]
}
```

The build requires a corresponding original SVG at `src/assets/example-study.svg`. The included graphics are authored in `tools/art.py`. Replace the authoring source or use separately named authorised assets; don't directly overwrite a generated original asset and expect it to remain after regenerating the art.

Category and level filters are derived from distinct class values. Search uses titles, category, level and summary in the catalogue; schedule search includes class title, level, category, model clock and day label. It is a local index, not full-text search or a remote database.

## Model days and sessions

Each day has a unique exact ISO date, readable label and headline. Each session has its own stable ID, a known class slug, known day, and strict local model clock values `start` and `end`.

```json
{"id":"example-session","class":"example-study","date":"2027-02-07","start":"14:00","end":"15:15"}
```

The builder rejects unknown classes, duplicate IDs, unknown days, malformed clock values and nonpositive intervals. All examples must belong to a class; every class needs at least one example session. The sorting order is date, start time and ID as a deterministic tie-breaker.

These clock values are fictional. They never imply real availability, actual venue, time-zone conversion, attendee records or reservation status. Do not use this static local model for real bookings.

## Content changes and stored IDs

Existing browser-local choices refer to session IDs. A changed edition can remove IDs; the planner then discards outdated and conflicting selections when loading. If you want to preserve an existing example session, keep its identity stable. For real schedule changes, a reviewed production backend would need a different data model and consent process; this demo has none.

Regenerate after editing. For removal/renaming of public routes, clear stale generated output and plan redirects on the chosen host. The static checker compares page count and deterministic file output to catch stale files.
