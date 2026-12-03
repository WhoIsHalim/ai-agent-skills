# Accessibility checklist

Targets WCAG 2.2 level AA. Run through this before calling a UI done.

## Color and contrast
- Body text against its background: at least 4.5:1. Large text (24 px, or 19 px bold): at least 3:1.
- UI parts and focus rings against neighbors: at least 3:1.
- Never use color alone to carry meaning (errors, status, chart series). Add text, icon, or pattern.

## Keyboard
- Every action works with keyboard only. Tab order follows reading order.
- Focus is always visible. Do not remove outlines without a replacement.
- No keyboard traps. Modals move focus in, trap it while open, and return it on close. Escape closes.
- Provide a "skip to main content" link on pages with repeated navigation.

## Structure and semantics
- One `h1`. Headings do not skip levels for styling reasons.
- Landmarks present: `header`, `nav`, `main`, `footer`.
- Lists are lists. Tables have `th` with scope. Buttons are `button`.
- Use ARIA only when native HTML cannot do the job. Wrong ARIA is worse than none.

## Forms
- Each input has a visible, programmatically linked `label`.
- Required fields and formats are stated before submit, not only after.
- Errors name the field, say what to fix, and are announced (for example `aria-live="polite"` or focus moved to the summary).
- Use correct `type` and `autocomplete` values.

## Images, media, motion
- Informative images have `alt` that states purpose. Decorative images use `alt=""`.
- Video has captions. Audio has a transcript. Nothing autoplays with sound.
- Respect `prefers-reduced-motion`. Nothing flashes more than three times per second.

## Targets and zoom
- Touch targets at least 24 by 24 CSS px (WCAG 2.2 AA, criterion 2.5.8). 44 by 44 is the stricter AAA level (2.5.5) and the better goal on touch screens.
- Layout works at 200 percent zoom and at 320 px width without horizontal scroll.
- Text can be resized without loss of content.
