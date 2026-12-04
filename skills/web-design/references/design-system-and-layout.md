# Design system, layout, and states

## Token starter (CSS custom properties)
```css
:root {
  color-scheme: light dark;
  --bg: #fbfbfa;  --surface: #ffffff;  --text: #1b1d1f;  --muted: #5d6368;
  --accent: #2455d6;  --danger: #b3261e;  --border: #d9dcdf;
  --space-1: .25rem; --space-2: .5rem; --space-3: 1rem; --space-4: 1.5rem; --space-5: 2.5rem;
  --radius: 8px;
  --font-body: "Inter", system-ui, sans-serif;
  --step-0: clamp(1rem, .95rem + .25vw, 1.125rem);
  --step-2: clamp(1.4rem, 1.2rem + 1vw, 2rem);
}
@media (prefers-color-scheme: dark) {
  :root { --bg:#121416; --surface:#1b1e21; --text:#ececec; --muted:#a2a8ad; --accent:#8fb0ff; --border:#33383c; }
}
```
Re-check contrast for every pair in both themes. Dark mode is a separate palette, not an inversion.

## Layout toolkit
- **Flow first.** Normal document flow, then Flexbox for one-dimensional rows or columns, then Grid for two-dimensional layouts.
- **Intrinsic grids:** `grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr))` adapts without breakpoints.
- **Container queries** (`@container`) size a component by its own box, not the viewport. Use them for cards and widgets reused in different slots.
- **Logical properties** (`margin-inline`, `padding-block`, `inset-inline-start`) make layouts work in both left-to-right and right-to-left text.
- Constrain reading width (`max-width: 65ch`) and center the main column.
- Avoid fixed heights on text containers. Avoid `100vh` for full-screen sections on mobile; prefer `100dvh` with a fallback.

## Right-to-left and multilingual pages
- Set `lang` and `dir` on `<html>` (`lang="ar" dir="rtl"`). Use `dir="auto"` for user-generated text of unknown direction.
- Use logical properties, and mirror directional icons (arrows, back buttons), not logos or media controls.
- Pick a font with real Arabic glyphs and test line height, since Arabic needs more vertical room. Do not letter-space Arabic text.
- Numerals: decide on Western or Arabic-Indic digits and use them consistently.
- Expect text expansion in translation: avoid fixed-width buttons.

## Every screen has five states
1. **Ideal:** data present.
2. **Empty:** say what goes here and offer the next action.
3. **Loading:** skeletons that match the final layout, to avoid layout shift.
4. **Error:** what failed, whether data was lost, and a retry action.
5. **Partial or offline:** show what you have and mark what is stale.

## Forms
- One column. Labels above inputs. Group related fields.
- Validate on blur and on submit, not on every keystroke. Keep entered data on error.
- Disable the submit button only while submitting, and show progress.
- Use the right input types (`email`, `tel`, `inputmode`, `autocomplete`) so mobile keyboards and autofill help.
- Destructive actions ask for confirmation or offer undo, and are visually separate from safe actions.

## Navigation and components
- Keep primary navigation to about seven items. Mark the current page with `aria-current="page"`.
- Tables: sortable headers are buttons, numbers right-aligned, responsive fallback (horizontal scroll in a labelled region, or stacked cards).
- Modals: only for blocking decisions. Use the native `<dialog>` element where possible.
- Toasts: short, auto-dismiss only for non-critical info, and announced with `role="status"`.
- Icons accompany text or have an accessible name. Icon-only buttons need `aria-label`.

## Tooling to verify visually
Screenshot the page at 360, 768, and 1280 px (Playwright or the browser's device mode). Look for overflow, clipped text, overlapping elements, and low-contrast text. Compare light and dark. Fix, then screenshot again.
