# Web design example

Open `index.html` in a browser. No build, no dependencies.

## Look at these first

1. **`styles.css`, top block.** Every colour, space, radius and duration comes from one token block, and dark mode is a second set of the same names. Nothing below it invents a value.
2. **`.btn`.** One rule set for every button. Variants only reassign `--btn-bg`, `--btn-fg` and `--btn-border`, so a new variant is three lines, not a new component. `min-height: 2.75rem` keeps the touch target at 44px.
3. **`app.js`, the save button.** The loading state keeps the label width by swapping the label for a spinner and text inside the same button, and `aria-busy` tells assistive tech what is happening.
4. **`.panel` and `@container`.** The stat card changes layout based on its own container width, not the viewport. That is what makes it reusable in a sidebar and in a full-width row.
5. **`dialog` and `@starting-style`.** The dialog animates in and out natively, with a `::backdrop` fade, and no JavaScript animation library. Browsers without `@starting-style` still get a working dialog.
6. **`.reveal` and the IntersectionObserver.** Reveal is a class toggle; motion is a transition that is removed entirely under `prefers-reduced-motion`.

## What this is not

- Not a framework starter. There is no build step and no router, on purpose: the point is the CSS and the patterns, and those survive a move to React, Vue or Astro unchanged.
- Not a design system. A real system adds documentation, versioning and tests for each component.
- The view transition is same-document only. Cross-document transitions need a server that supports them.

## Try changing one thing

Set `--accent` to a colour from the product's own world and watch how many places follow. If you have to touch more than the token block, the tokens are not doing their job yet.
