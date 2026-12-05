# Web design skill card

Making an interface that looks deliberate, works on a mid-range phone, and can be operated without a mouse.

## When to use

- Creating or reshaping a page, component, landing page, dashboard or design system.
- Choosing component, styling and animation libraries.
- Accessibility, performance and SEO work on an existing page.

## When not to use

- Backend APIs and data: `backend`.
- Native mobile screens: `mobile`.
- Long-form copy and editorial voice: `content-creation`.

## Inputs you need

The brief and the one action the page exists for, the audience and their devices, existing brand constraints, the content itself, and the target browsers.

## Outputs to expect

A design direction with reasons, a component and library choice from the comparison table, accessible markup patterns, motion that respects `prefers-reduced-motion`, measured performance, and a screenshot set at three widths in both themes.

## Files in this skill

| File | Use it for |
|---|---|
| `references/design-system-and-layout.md` | Tokens, spacing, type scale, layout |
| `references/buttons-and-controls.md` | States, hit areas, focus, disabled |
| `references/component-and-ui-libraries.md` | Library comparison, dated |
| `references/motion-and-interaction.md` | Timing, easing, reduced motion |
| `references/accessibility-checklist.md` | Contrast, keyboard, screen reader, forms |
| `references/performance-seo-responsive.md` | Core Web Vitals, responsive rules, metadata |

## Limits

Aesthetic judgement is not measurable; the checklist is. Library status is dated in `CLAIMS.md`. Nothing here replaces looking at the rendered page in a real browser.

## Right and wrong

**Wrong:** "Add a subtle gradient and a shadow to every card."
**Why:** uniform decoration flattens hierarchy, and everything looks equally important.
**Right:** one element carries the emphasis, the rest recede; shadows appear only where elevation means something.

**Wrong:** `outline: none` on focus because the default ring is ugly.
**Why:** keyboard users lose their place entirely.
**Right:** `:focus-visible` with a ring that matches the design and clears contrast requirements.

## Verification

- Screenshots at 375, 768 and 1440 px in light and dark.
- Keyboard-only pass through every interactive element.
- Lighthouse and axe on the built page; LCP, INP and CLS against the thresholds.
