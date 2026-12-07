# Modeler Visual Profile 10 — implementation handoff

Design authority: https://github.com/LineageWorks/plainroot-docs/blob/main/plainroot-modeler-design-bible.md (approval commit 664546d).

150 SVGs: 21 symbol masters, 12 symbol sheets, 13 marker masters, 2 marker sheets, 18 workspace, 22 authoring, 18 composition/template, 20 diagnostic/review, 22 adaptive/integration, 2 branding. Existing Digital Leaf original masters embedded in branding studies, no icon replacement. Repository LICENSE applies.

On 2026-12-07, the verifier matched all 150 SVGs to the manifest and rendered
each twice with Inkscape 1.4.4 (`dcaf3e7d9e`). The PNG hashes matched across
both runs. The default Meson install excluded the review candidate and
preserved the approved File Manager icon exports.

## Outstanding gates
- Inspect the rendered sheets at native and small sizes and resolve the open layout and notation findings.
- Correct ERD structured-member study placeholder C4 canvas; check workspace compact header overlap, expanded composition connectors, cardinality endpoint geometry and hollow UML markers; verify SysML 2 notation against normative sources. Generic study geometry is not runtime authority.
- Replace illustrative translations with native catalogs; capture five locales, three sizes, light/dark and targeted high contrast, rotation and fractional scaling. Native screenshots separate from studies.
- Implement approved directions incrementally; retain semantic validation, explicit proposal approval, revision checks and owner-side undo. Shared infrastructure research not a blocker. Reconcile with existing roadmap and source before changes.
- Native performance, AT-SPI and participant acceptance pending. Do not label this package production-verified or visually approved until review.
