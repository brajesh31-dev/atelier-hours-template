# Atelier Hours

**A workshop almanac that actually lets readers make a plan.** Atelier Hours is an original static creative-workshop catalogue template with a fictional three-day study edition, six complete class descriptions, twelve example sessions and a local personal agenda. Its printed ticket and study-sheet aesthetic uses a warm butter-paper background, ink navy, vermilion registration marks, bold grotesk typography and individually authored graphic plates.

![Paper Rhythm — original illustrated example study](src/assets/paper-rhythm.svg)

> **[Live development preview](https://brajesh31-dev.github.io/atelier-hours-template/):** This is a fictional educational template, not a real programme or available course. All descriptions and dates are illustrative. The planner selects example sessions in a browser-local list only; it does not reserve a seat, register a participant, accept payment, send an email or request personal data. Local tests, hosted browser verification, Pages deployment and CodeQL passed. The original-code licence remains pending; this preview confers no redistribution grant.

## Contents

- [The study edition](#the-study-edition)
- [What's included](#whats-included)
- [Quick start](#quick-start)
- [How the local planner works](#how-the-local-planner-works)
- [Editing the catalogue](#editing-the-catalogue)
- [Design and accessibility](#design-and-accessibility)
- [Publishing and security](#publishing-and-security)
- [What has been verified](#what-has-been-verified)
- [Repository map](#repository-map)
- [Documentation and originality](#documentation-and-originality)

## The study edition

The template uses the fixed fictional dates **5–7 February 2027** to demonstrate how an event catalogue and a schedule fit together. These are *not* actual offerings. There is no live clock, venue, real instructor, price, actual attendance count, waitlist or availability claim.

| Study | Discipline | Level | Example work |
|---|---|---|---|
| Paper Rhythm | Paper | Intro | Three different visual arrangements |
| Colour Index | Colour | Intro | A labelled three-swatch palette study |
| Fold Study | Paper | Intro | Four-panel publication model |
| Letter Atlas | Type | Practice | Two headline compositions and a type hierarchy |
| Repeat Room | Pattern | Practice | Compact, open and interrupted repeat motifs |
| Surface Notes | Colour | Practice | Annotated abstract texture cards |

Every detail page explains the fictional learning goal, the outcome, simple sample materials, accessible alternatives and a three-step study outline. The example art is an illustration of the idea, not a photo of an actual class or student project.

<p><img src="src/assets/colour-index.svg" alt="Colour Index original study plate" width="48%"> <img src="src/assets/letter-atlas.svg" alt="Letter Atlas original study plate" width="48%"></p>

## What's included

| Route or feature | What it does |
|---|---|
| Home | Distinct oversized almanac masthead, three illustrated plates, selected classes and three day tickets |
| Classes | Complete catalogue, category/level filters and title/description search intersect |
| Six class detail pages | Full specific content, study steps, accessible alternatives and matching example sessions |
| Schedule | Twelve model sessions grouped into three dates; search/day/category/level filters; actual empty and reset states |
| My agenda | Local selections, overlap feedback, chronological grouping, duration totals, remove and clear controls |
| About | Clear fictional boundary and native FAQ disclosure elements |
| Privacy | Actual local storage and external-service boundary |
| 404 | Original error page, excluded from indexing |
| Static source | Editable JSON, native JS modules, CSS, original SVG illustrations |
| Delivery | Deterministic build, actual hosted browser gate, pinned Actions Pages and CodeQL; reusable source release withheld |

Twelve canonical static pages and a custom 404 are generated. No client-only route mock is involved. The class pages and schedule remain useful without JavaScript. Selection controls do not appear until the planner logic is available.

## Quick start

You need Python 3.10+ and Node 22+ to build and run the local tests. Building does not require a package manager or additional dependencies.

```sh
python3 tools/art.py
python3 tools/build.py
python3 tools/verify.py --deterministic
node tools/model-check.mjs
node tools/interaction-check.mjs
python3 tools/preview-check.py
python3 -m http.server 8000 --directory site --bind 127.0.0.1
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). The normal links and selections use only the static site and your own browser storage. The built `site/` folder is included as a reproducible artifact, not the primary editable source.

The actual browser matrix uses an existing Chrome/Chromium executable (no browser download):

```sh
BROWSER=/path/to/chrome node tools/browser-check.mjs site
```

This serves the static site on a temporary loopback port using the configured deployment subpath. It starts a fresh ephemeral Chrome profile and exercises all routes and actual controls through Chrome DevTools Protocol. The local launcher was checked and points to an absent binary; actual browser execution must be obtained through the hosted workflow.

## How the local planner works

The planner is a genuine deterministic scheduling model, rather than a decorative button. It stores only selected example session IDs in browser local storage under the key `atelier-hours-agenda-v1`. There are no user names, emails, enrolment records, payment details, reservations or actual calendar events.

```mermaid
flowchart TD
  A["Browse a fictional class or date"] --> B["Choose a model session"]
  B --> C{"Already selected?"}
  C -- Yes --> D["Remove selection"]
  C -- No --> E{"Overlaps same-day interval?"}
  E -- Yes --> F["Explain conflict; preserve existing plan"]
  E -- No --> G["Add and sort by date/time"]
  D --> H["Update count and total minutes"]
  G --> H
  H --> I["Save only synthetic IDs locally"]
  I --> J["Review agenda or clear all"]
```

The clock model uses half-open intervals: start inclusive, end exclusive. Two same-day sessions conflict when the start of each is before the end of the other. A session ending at 11:30 and another starting at 11:30 are compatible. The example sessions intentionally include conflicts to let a reader evaluate the actual behavior. Different days never overlap in this model.

Consider the first model Friday:
- Paper Rhythm: 10:00–11:30
- Colour Index: 11:00–12:15
- Fold Study: 11:30–12:45

Add Paper Rhythm, then try Colour Index. The app explains the overlap and leaves the existing selection unchanged. Fold Study starts when Paper Rhythm ends, so the planner accepts it. The total becomes 2h 45m. Choose an additional example on another day to verify independent dates. The agenda lists all selected model sessions chronologically and can remove or clear them individually.

The chosen session button changes to “Remove from agenda” and exposes a pressed state. The conflict message names both intervals. A storage update from another tab is normalised rather than trusted. Invalid, outdated, conflicting or duplicate stored IDs are discarded. If storage is unavailable, the current page still works in memory but may not persist when navigating.

No live timezone conversion is performed. There is no external service, calendar integration, registration form, mailto link or actual notification.

## Editing the catalogue

All fictional content and clocks live in `src/catalog.json`. Every class has a stable lowercase slug, display number, description, category, level, outcome, sample materials, accessible alternative and ordered study steps. A corresponding SVG illustration is authored in `tools/art.py` or can be replaced with your own properly authorised graphic.

Every day has an exact model date, label and heading. Every session has a unique ID, a known class slug, known date, and strict `HH:MM` start/end where start is before end. Do not supply overnight intervals: split them into separate model days or extend the model with new tests.

Change dates, titles or art with care; existing stored IDs are not a real attendee database and can be safely discarded when a model edition changes. Keep IDs stable when editing sample text. Never treat the template's sample clock choices as actual availability.

See [Content and customisation](docs/CONTENT.md) for detailed field examples and [Planner model](docs/PLANNER.md) for precise interval and storage rules.

## Design and accessibility

Atelier Hours is intentionally distinct from a portfolio casebook: its primary interface is the catalogue and a chronological workshop schedule. The original illustrative art shows paper arrangements, type hierarchy, abstract colours, repeats and pattern texture. The large headline and day tickets make the edition recognisable before the reader starts comparing sessions.

The system uses system fonts, high-contrast colour tokens, meaningful labels, native links, select controls, buttons and details/summary FAQs. A visible status region reports changes. Mobile navigation is expandable and closes on Escape; a skip link targets the main landmark. Touch targets and text should remain usable on 320 px screens. Reduced motion removes hover movement and transitions.

Without JavaScript, all content, class details and the complete model timetable are available. The interactive filters and selection buttons stay hidden rather than appearing to work when no behavior is available. The agenda page explains the JavaScript requirement.

See [Visual design](docs/DESIGN.md) and [Accessibility](docs/ACCESSIBILITY.md). The hosted browser gate passed and the live homepage was visually inspected. Formal accessibility conformance and independent manual assistive-technology certification are not claimed.

## Publishing and security

The intended candidate URL is `https://brajesh31-dev.github.io/atelier-hours-template/`. Replace the canonical base URL if repository identity or domain changes, and regenerate. The static build creates the canonical URLs, page metadata, sitemap and robots file together.

The Pages workflow validates the generated artifact, runs the pure model, synthetic DOM, static, loopback HTTP and hosted real-browser gates, then deploys in a separate Pages-permissions job. CodeQL analyzes JavaScript, Python and workflow code using a pinned reviewed action. It does not suppress findings.

The optional source release workflow is a **separate withheld draft pending owner-specific approval**, not enabled in this public preview. It requires exact current main and successful same-commit Pages and CodeQL runs; verify-only is the default. A separate explicitly enabled release job attaches a new immutable ZIP, checksum and per-file manifest. It performs no registry operations and stops rather than overwrite a version/tag. A release must not be dispatched until the owner has approved distribution and any applicable licence.

This development preview intentionally has no current licence grant. The owner reviews the rights and release terms separately. See [NOTICE.md](NOTICE.md) for provenance, and [SECURITY.md](SECURITY.md) for exact data boundaries.

## What has been verified

- **Pure model:** 12 valid IDs, strict clock parsing, duplicate/invalid ID rejection, same-day overlaps rejected, touching endpoints and different dates accepted, sorted selection, total minutes and removal.
- **Actual app synthetic DOM contract:** local storage repair, Add/Remove state, conflict messages, duration/count, clear, cross-filter intersection, no matching results, reset, and mobile menu behavior. This is not a real browser or visual result.
- **Static:** 13 HTML pages (12 canonical routes plus 404), 244 local links/resources, 56 unique page ID declarations, 18 image references, seven original SVGs and 24 session buttons bound to 12 exact session IDs. Nine exact SVG URL/reference security regressions passed.
- **Determinism:** two independent generated builds are byte-identical to the supplied site.
- **Local HTTP:** all 27 generated files served byte-identically through a loopback preview.

The actual CDP matrix is supplied for 78 route/viewport/motion combinations (13 routes × 930/390/320 px × both motion preferences), plus real class/schedule filter actions, trusted keyboard and touch selection, overlap/adjacent/different-day cases, persistent agenda, total, remove/clear, invalid-storage repair, mobile menu and error pages. No external network, actual download, media or communication is permitted. The local Chrome binary is absent; no installer workaround was attempted and no local browser pass is claimed. The [actual hosted Pages gate](https://github.com/brajesh31-dev/atelier-hours-template/actions/runs/52213878598) passed all 78 route/viewport/motion combinations and required native interactions at exact commit `029bd58a72e207c1928af1b043ad382c6530ddeb`. All twelve canonical production URLs returned HTTP 200, byte-identical to generated pages, as did robots/sitemap; an unknown URL returned HTTP 404 with the exact error page. [CodeQL](https://github.com/brajesh31-dev/atelier-hours-template/actions/runs/52213878446) passed and all four actual security alert lists had zero open findings.

## Repository map

```text
src/catalog.json       editable fictional class/day/session data
src/style.css          original responsive almanac design
src/planner.mjs        pure deterministic agenda interval model
src/app.mjs            accessible DOM interaction and local storage
src/assets/            six original study plates + favicon
tools/art.py           original vector art authoring
tools/build.py         static HTML/data modules and SEO generator
tools/model-check.mjs  pure interval and selection test
tools/interaction-check.mjs actual app synthetic DOM contract
tools/verify.py        static/security and deterministic checks
tools/preview-check.py actual local HTTP file check
tools/browser-check.mjs actual Chrome gate
tools/package-release.py deterministic source/site archive draft
site/                  generated static output
docs/                  detailed content, planner, design and launch guides
.github/               pinned CI, Pages and CodeQL; reusable release workflow withheld
```

## Documentation and originality

- [Content editing](docs/CONTENT.md)
- [Planner model and local storage](docs/PLANNER.md)
- [Visual design](docs/DESIGN.md)
- [Accessibility](docs/ACCESSIBILITY.md)
- [Testing](docs/TESTING.md)
- [Deployment and SEO](docs/DEPLOYMENT.md)
- [Security](SECURITY.md), [Contributing](CONTRIBUTING.md) and [Notice](NOTICE.md)

Public Framer Marketplace listings [Handsel](https://www.framer.com/marketplace/templates/handsel/), [Clay Yard](https://www.framer.com/marketplace/templates/clay-yard/) and [Workshop Desk](https://www.framer.com/marketplace/templates/workshop-desk/) were studied only for the broad workshop-catalogue and schedule/detail-page conventions. Atelier Hours uses independent content, original art, code, a print-almanac visual system and a different local planning interaction. No marketplace source or artwork, paid remix, fonts, third-party testimonial or design asset is copied. This is not an actual Framer project or affiliated marketplace product.
