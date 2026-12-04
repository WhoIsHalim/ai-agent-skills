# Buttons and interactive controls

## Semantics first
- `<button type="button">` for actions, `<a href>` for navigation. Never a `div` with a click handler.
- Set `type` explicitly. Inside forms, the default is `submit`.
- A link styled as a button is fine. A button styled as a link is fine. Keep the element honest.
- Disabled: prefer `aria-disabled="true"` plus ignoring the click when you want the control to stay focusable and explain why. Use the `disabled` attribute when it should drop out of the tab order.

## Hierarchy
| Variant | Use | Count per view |
|---|---|---|
| Primary | The one main action | 1 |
| Secondary | Alternative actions | few |
| Tertiary / ghost | Low-emphasis actions, toolbars | many |
| Destructive | Deletes, irreversible changes | only where needed, confirm or offer undo |
| Link | Navigation inside text | any |

Label with a verb and object: "Save changes", "Delete project", not "Submit" or "OK".

## Sizing and spacing
- Minimum target 24 by 24 CSS px (WCAG 2.2 AA 2.5.8). Aim for 40 to 48 px height on touch.
- Padding about 0.6em by 1.1em as a starting point. Use `min-height`, not fixed height, so larger user text does not clip.
- Gap between adjacent buttons at least 8 px.
- Icon plus text: 8 px gap, icon aligned to the text's cap height. Icon-only buttons need `aria-label` and a tooltip.

## A production button in plain CSS
```css
.btn {
  --btn-bg: var(--accent);
  --btn-fg: #fff;
  display: inline-flex; align-items: center; justify-content: center; gap: .5rem;
  min-height: 2.75rem; padding: .6em 1.1em;
  font: 600 var(--step-0)/1 var(--font-body);
  color: var(--btn-fg); background: var(--btn-bg);
  border: 1px solid transparent; border-radius: var(--radius);
  cursor: pointer; text-decoration: none;
  transition: background-color .15s, box-shadow .15s, transform .08s;
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;           /* removes double-tap zoom delay */
}
.btn:hover { background: color-mix(in oklab, var(--btn-bg), black 10%); }
.btn:active { transform: translateY(1px); }
.btn:focus-visible { outline: 3px solid color-mix(in oklab, var(--btn-bg), white 40%); outline-offset: 2px; }
.btn[aria-disabled="true"], .btn:disabled { opacity: .5; cursor: not-allowed; }
.btn[aria-busy="true"] { position: relative; color: transparent; pointer-events: none; }
.btn[aria-busy="true"]::after {
  content: ""; position: absolute; width: 1.1em; height: 1.1em; border-radius: 50%;
  border: 2px solid var(--btn-fg); border-right-color: transparent; animation: spin .7s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .btn { transition: none; } .btn[aria-busy="true"]::after { animation-duration: 2s; } }
@media (forced-colors: active) { .btn { border-color: ButtonText; } }
```
Why these details: `touch-action: manipulation` removes tap delay, `color-mix` derives hover states from one token, `:focus-visible` shows rings for keyboard users only, `forced-colors` keeps buttons visible in Windows high contrast mode.

## Loading and async behavior
- On click: set `aria-busy="true"`, block repeat clicks, keep the width stable (no layout shift), restore on completion.
- Announce results with a polite live region or a toast with `role="status"`.
- Optimistic updates for low-risk actions, with rollback and an error message.
- Debounce search and autosave. Do not debounce primary submit buttons: disable them while pending.

## Variants with CSS variables (one rule, many looks)
```css
.btn--secondary { --btn-bg: transparent; --btn-fg: var(--text); border-color: var(--border); }
.btn--danger    { --btn-bg: var(--danger); }
.btn--ghost     { --btn-bg: transparent; --btn-fg: var(--accent); }
```
Hover for transparent variants needs its own rule (`background: var(--surface-hover)`), since `color-mix` against transparent looks wrong.

## Touch and pointer
- Use `@media (hover: hover) and (pointer: fine)` to apply hover-only effects, so touch devices do not get stuck hover states.
- Use `pointer: coarse` to enlarge targets.
- Never rely on hover to reveal essential actions.

## Toggle, split, and menu buttons
- Toggle: `aria-pressed="true|false"`. State change must not rely on color alone.
- Disclosure (accordion, menu trigger): `aria-expanded` and `aria-controls`.
- Split buttons: two buttons, the second with `aria-haspopup="menu"`.
- Use a library menu primitive for dropdown menus (see `component-and-ui-libraries.md`).

## Pitfalls
- Removing outlines with no replacement.
- Using `opacity` on disabled text that falls under 3:1 contrast: acceptable for disabled, but never for enabled states.
- Hover-only tooltips for essential info.
- Two primary buttons on one screen.
- Button text that wraps awkwardly on small screens: allow wrapping and keep `text-wrap: balance`.
- `pointer-events: none` used instead of real disabling, which leaves the button keyboard-activatable.
