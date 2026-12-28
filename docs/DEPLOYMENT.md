# Deployment and SEO

## Publish the static output only after review

Set the intended base URL in `src/catalog.json`, using the actual public HTTPS address and trailing slash. The initial candidate anticipates `atelier-hours-template` under the user's GitHub account. If the name or host changes, edit the base URL and regenerate; do not leave stale canonicals.

Before a reusable source release, the owner must review the artwork and original code rights, approve any distribution licence and verify that all fictional claims remain labelled. This candidate does not grant a license or represent a real workshop. If repurposing the layout for a real programme, replace dates and descriptions truthfully; a real booking integration is a separate project requiring security and privacy review.

## GitHub Pages

The pinned workflow generates and validates the site, runs pure model, synthetic DOM, static, deterministic, local HTTP and actual hosted Chrome checks. It uploads only the verified static artifact. The deployment job has Pages permissions separate from the read-only build.

Enable GitHub Pages with GitHub Actions as the source only once authorized. A successful run for the intended main SHA is necessary to claim a live site. Check every canonical route and actual interaction before reporting completion.

The [live development preview](https://brajesh31-dev.github.io/atelier-hours-template/) passed the initial [hosted gate](https://github.com/brajesh31-dev/atelier-hours-template/actions/runs/52213878598); all 12 canonical pages matched generated output byte-for-byte. The reusable source release remains withheld pending specific owner approval. No licence grant is made by the preview.

## Search and social metadata

The generated ordinary pages each have a title, description, canonical URL, Open Graph title/description/image and basic WebPage structured data. Sitemap entries and canonical URLs derive from the same configured base URL. Robots links to that sitemap; the error page is not indexed.

No Event schema is used, because this is a fictional almanac rather than a real programme. No prices, availability, review or instructor claims are fabricated. The SVG plates are local original images; social networks may not display SVG previews, so use accurately licensed raster sharing images if required later. The template does not promise search ranking or third-party social preview behavior.

## Manual source release draft

The separately prepared release workflow is withheld from this public development preview until owner-specific licence approval; its draft defaults to verify-only, with exact current main and a new semantic tag. It requires a successful same-commit Pages and CodeQL workflow. Only when the owner has reviewed and explicitly approved distribution and enables the attach flag does a separate release-write job create a ZIP release, checksum and manifest. Existing tags/releases are never overwritten. There is no npm, GitHub Packages or other registry publication.

A static catalogue can be hosted elsewhere as well. Serve the `site/` files with directory index routing and a suitable not-found page. Review host logging and any analytics additions independently.
