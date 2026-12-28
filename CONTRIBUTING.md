# Contributing

Treat Atelier Hours as a complete fictional workshop catalogue, not a real booking business. Useful changes improve the reader's ability to find a study, understand its outline or select compatible example sessions.

## Development

Edit `src/catalog.json`, `src/style.css`, the planner or the original art authoring code. Regenerate the site after edits. Run pure interval tests, the synthetic DOM contract, static/deterministic verification and the local HTTP preview. Where Chrome already exists, run the actual browser matrix and report genuine evidence.

Model changes must preserve these cases: same-day overlap rejected, touching boundaries accepted, different-day independence, unknown and duplicate IDs rejected, sorted output and accurate totals, remove/clear, invalid local-storage recovery. Catalogue changes must preserve filter intersection, zero-result reset and full readable no-JS content.

Do not introduce fake client claims, actual schedules, names of unapproved instructors, external booking or payments, personal data or protected artwork. Report only checks that actually ran. Document visible or keyboard behavior changes and keep the generated output in sync.

Main should remain deployable. Review the actual changes and generated pages before merging. Any public release and licence grant requires the owner's explicit review; an existing release or tag must never be overwritten.
