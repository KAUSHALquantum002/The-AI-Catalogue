# ADR-0009 — Space Age catalogue preview

Rejected · 2026-12-30 · After reviewing the prototype, the owner requested a return to [ADR-0006](0006-design.md) and the [category palette](../tasks/TASK-0015-category-colors.md).

The [current homepage](0006-design.md) uses system type, blue controls and a glass illustration. The new brief requests warm paper, flat illustrations and instrument-style data. Use the existing Django browse template and restrict the new design to local review. Adopt the new presentation for production only after owner review.

Use ivory #F7F3EA, white panels, ink #1E1B16 and charcoal #6B6358. Reserve orange #E0633D for the hero and selection, teal #1F7A72 for supporting controls and gold #D9A441 for secondary indicators. Retain category colors on their labeled chips. Use Space Grotesk for headings, IBM Plex Sans for reading and system monospace for numbers. Bundle the Latin fonts and notices locally. The custom vector artwork uses three flat inks. A short transition and reduced-motion support replace animated decoration.

The alternative was to recolor the existing glass design. A new illustration and type treatment better reflect the brief. Keep the shared browse behavior and existing evidence states. The design requires no new database fields, scores or external services. Revert by removing the local theme include. Check fonts, contrast, layout and keyboard behavior before adopting this direction. See [TASK-0017](../tasks/TASK-0017-space-age-preview.md).
