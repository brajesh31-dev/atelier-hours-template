# Security and privacy policy

This static template has no backend, real booking, registration, payment, personal data collection, contact form, email, analytics or calendar integration. It stores only synthetic session IDs in a single browser-local key. Work catalogue, fixed model dates and session definitions are generated from editable JSON.

Source text is escaped when generating HTML. The browser model validates strict clocks, known session IDs, duplicate selections and same-day interval overlaps. Stored IDs from previous editions or tampered local storage are normalised or discarded. The UI builds agenda text using DOM element creation and `textContent`, not untrusted markup. Runtime URLs and session links refer to generated static routes.

Generated pages have a restrictive Content Security Policy: local scripts/styles/images only, no connection requests, no form action, no base injection and no embedded object. No third-party resources are loaded at runtime. Original SVG validation permits only the exact parsed standard namespace and local paint references; structural checks reject embedded scripts, images, external URLs and event handlers.

## Reporting

Report sensitive vulnerabilities through private vulnerability reporting when the repository owner enables it. Otherwise contact the maintainer without publishing exploit details. Include the actual commit, route, steps, expected data boundary and observed result. Never submit private records, actual reservation details, credentials or real payment information as evidence.

## Maintenance and future services

Any future booking, payment, mail, analytics, account or external calendar feature changes the security and privacy boundary; obtain separate approval, design appropriate data handling and revise the documentation before introducing it. Do not turn the current local model into a service accidentally.

GitHub actions are pinned, and CodeQL covers JavaScript, Python and action definitions. Release checks require actual successful exact-commit Pages and CodeQL results. Do not suppress findings or bypass failed checks. No licence or public distribution is granted by this candidate.
