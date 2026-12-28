# Testing and troubleshooting

## Local commands

```sh
python3 tools/art.py
python3 tools/build.py
python3 tools/verify.py --deterministic
node tools/model-check.mjs
node tools/interaction-check.mjs
python3 tools/preview-check.py
```

The pure model checks strict clock parsing, positive intervals, duplicate ID rejection, same-day overlap, touching endpoints, different dates, sorted selection, duration, removing a selection, and malformed/unknown stored IDs.

The synthetic DOM test executes the built app module using local synthetic elements and verifies the real handlers' state changes. It covers invalid stored ID repair, add/conflict/adjacent/different-day/remove/clear transitions, actual status/count/button state, intersecting filters, empty/reset and the mobile menu. It does not claim browser rendering or assistive technology verification.

The static validator checks the actual generated pages, local links/resources, canonical sitemap, unique element IDs, label/ARIA targets, image dimensions, each session button's synthetic ID, external media and form absence, storage boundary, CSP, JavaScript syntax, and exact SVG namespace/reference security checks. With deterministic mode it builds two fresh directories and compares each output byte against the supplied site.

The HTTP preview serves all actual generated files on loopback and checks their content bytes. It verifies real static directory entrypoints without contacting an external service.

## Browser matrix

```sh
BROWSER=/path/to/existing/chrome node tools/browser-check.mjs site
```

Chrome is started with a temporary local profile and a loopback server, not a real workshop or booking service. Its CDP operations use fixed executable functions and structured selector/value arguments. No browser download is attempted.

Expected coverage: 13 pages × 3 widths × 2 motion modes = 78 actual route combinations. Additional interaction tests exercise class and schedule filter intersections, empty reset, direct query state, native keyboard selection, overlapping choices rejected, touching/different-day choices accepted, total time, cross-route persistence, remove/clear, trusted mobile touch, Escape focus and invalid-storage recovery. Network and browser errors are checked, and actual downloads are denied.

Current local result: pure model, synthetic DOM, static/deterministic and HTTP preview all pass. The local Chromium executable is absent even though its launcher is present; no local browser pass is claimed and no installer workaround was attempted. The exact hosted [Pages run 52213878598](https://github.com/brajesh31-dev/atelier-hours-template/actions/runs/52213878598) at `029bd58a72e207c1928af1b043ad382c6530ddeb` passed all 78 actual route/viewport/motion combinations plus the real interaction checks. All 12 canonical URLs, robots and sitemap were served byte-for-byte; a deliberate missing route returned the exact custom 404 page. [CodeQL](https://github.com/brajesh31-dev/atelier-hours-template/actions/runs/52213878446) passed; actual four security lists had no open findings.

## Troubleshooting

| Symptom | Check |
|---|---|
| Missing class art | The class slug and SVG filename must agree with the source |
| Missing class sessions | Every class needs a known fictional session in the catalogue |
| Model conflict unexpectedly reported | Compare the date and exact half-open start/end intervals |
| Selection not retained after navigation | Browser storage may be disabled; the status warns when persistence is unavailable |
| Old selection disappears | Invalid, overlapping or outdated model IDs are deliberately discarded |
| No matches | Clear the category/day/level/search combination |
| Incorrect public route/404 | Update the intended base URL and rebuild; custom not-found uses the deployment path |
| Browser unavailable | Use an existing Chrome executable or hosted workflow; do not claim an unrun check passed |
| Hosted security finding | Fix the underlying source/test implementation; do not suppress the analyzer |

## Local release candidate

After owner review and approved distribution terms, the local package script can generate a deterministic source/site ZIP plus checksums and per-file manifest. It performs no publication. The withheld draft manual GitHub release workflow separately gates attachment on exact successful Pages and CodeQL results.
