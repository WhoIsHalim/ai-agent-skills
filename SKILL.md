---
name: web-design
description: Design and build web interfaces with a clear point of view, solid usability, and accessibility. Use when creating or reshaping a page, component, landing page, dashboard, or design system, or when asked to make a UI look better.
---

# Web design

Good web design is a set of decisions made for one specific subject and audience. Generic output comes from skipping those decisions. This skill covers how to make them, then how to build them well.

## 1. Pin down the brief before touching code

Write down, in a few lines:
- **Subject:** what this product or page is actually about.
- **Audience:** who uses it, on what device, in what mood.
- **Primary job:** the one thing the page must help someone do.
- **Constraints:** brand assets, framework, browser support, performance budget.

If any of these is missing and cannot be inferred from the project or conversation, propose a concrete answer and confirm it. Do not design for "a modern SaaS".

## 2. Make a small design plan

Before building, produce a compact token set:
- **Color:** 4 to 6 named values (background, surface, text, muted text, accent, danger). Check text contrast (see `references/accessibility-checklist.md`).
- **Type:** one or two families, a defined scale (for example 1.25 ratio), line heights, and the weights used.
- **Space and shape:** a spacing scale (4 or 8 px base), one radius rule, one elevation rule.
- **Layout:** a sentence describing the structure plus a rough ASCII wireframe.

Then critique the plan against the brief. If a choice would fit any similar product unchanged, replace it with something drawn from the subject's own world (its materials, vocabulary, imagery).

## 3. Build with these defaults

- Semantic HTML first: `header`, `nav`, `main`, `section`, `button`, `a`. Use a button for actions and a link for navigation.
- Mobile first. Start at 360 px wide, add breakpoints where the content breaks, not at device names.
- CSS custom properties for the tokens above. Keep selectors low in specificity and avoid `!important`.
- Fluid type and spacing with `clamp()` where it helps. Keep body line length under about 75 characters.
- Real content. Write true headings and copy for the subject. Lorem ipsum hides layout problems.
- Images: set width and height, use `loading="lazy"` below the fold, supply `alt` that describes purpose.
- Motion: only for feedback to a user action or one deliberate entrance. Respect `prefers-reduced-motion`.
- Every interactive element has hover, focus-visible, active, and disabled states.

## 4. Hierarchy and restraint

- One focal point per screen. Make it clearly the largest, highest-contrast, or most isolated element.
- Group by proximity before adding borders or boxes. Whitespace is cheaper than lines.
- Limit emphasis. If everything is bold, nothing is.
- Spend visual boldness in one place and keep the rest quiet.
- Avoid template tells: identical rounded cards for everything, gradient washes as decoration, an eyebrow label above every heading, stock hero with one accented word.

## 5. Writing in the interface

Name things by what the user wants, not by how the system works. Buttons say what happens ("Save changes"). Keep one name for one action through the whole flow. Error messages say what went wrong and how to fix it.

## 6. Verify

Render it. Check at 360, 768, and 1280 px. Tab through the page with the keyboard. Run the checklists in `references/accessibility-checklist.md` and `references/performance-seo-responsive.md`. Fix issues, then look again. Do not call the work done from the code alone.

## References

- `references/accessibility-checklist.md`: contrast, keyboard, forms, and media checks.
- `references/performance-seo-responsive.md`: Core Web Vitals, responsive images, fonts, buttons, cross-browser checks, and search visibility.
