# Accessibility

This template uses practical native accessibility patterns without claiming formal conformance certification. Test the actual deployment with assistive technology and zoom before commercial use.

## Reading and navigation

Every page has a single H1, main landmark, skip link and navigation landmark. The responsive menu is a native button with expanded state and explicit target. Escape closes it and returns focus. No essential navigation link disappears for a no-JS reader.

Original art uses descriptive alt text and explicit dimensions; SVG content has a title and description. Images support the workshop content but do not replace the study outline.

## Filters and selections

Search and select controls have visible labels. The count is a polite live status region. Intersecting filters update the real list; zero matches expose a reset action that restores focus to search. On the schedule, a date heading is hidden only if all its rows are hidden.

Each example-session action uses a native button, a meaningful Add/Remove label and `aria-pressed`. The local status region reports conflicts without relying on color. Overlapping choices leave the existing selected state unchanged. Agenda remove buttons have contextual accessible labels containing the study title and clock. Clearing returns focus to the resulting empty-state link.

## No real service

No form submission, booking, signup or payment occurs. The template never asks a reader for a name, contact information or real appointment. The model IDs are synthetic. The default page makes this distinction explicit.

## Responsive and motion checks

The hosted real-browser matrix targets 930 px, 390 px and 320 px with both motion settings. It checks document width, image decoding, all routes and actual interactive behaviors. The menu, filter controls and model-selection buttons are native keyboard targets. Motion is limited to optional hover feedback; reduced motion removes the movement.

The current local static verifier confirms route/headings, unique IDs, label/ARIA references, images and generated session-action wiring. Pure-model and synthetic DOM checks passed. The hosted browser matrix passed 78 route/viewport/motion combinations and actual keyboard/pointer/touch agenda and filtering checks. The live homepage was visually inspected. Independent assistive-technology, focus at text zoom and other manual conformance checks remain recommended.
