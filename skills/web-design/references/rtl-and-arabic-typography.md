# RTL and Arabic typography

Direction is not a mirror switch. A layout is either built on logical properties from the first line of CSS, or it is retrofitted with overrides that break the moment a component is reused.

## Contents

- Set direction at the document, not per component
- Use logical properties, never left and right
- What mirrors and what must not
- Mixed Arabic, Latin and numbers
- Typography rules specific to Arabic script
- Forms, tables and dense UI
- Testing checklist

## Set direction at the document, not per component

```html
<html lang="ar" dir="rtl">
```

`lang` matters as much as `dir`: it drives font fallback, hyphenation, screen reader pronunciation and spellcheck. For a string of unknown direction (a user name, a search result, a message body), let the browser decide with `dir="auto"`, and isolate it with `<bdi>` so it cannot reorder the surrounding sentence.

A component that sets its own `dir` to compensate for a global one is a bug report waiting to happen. One direction per document, and every component inherits it.

## Use logical properties, never left and right

| Instead of | Write |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-left` | `padding-inline-start` |
| `left` / `right` (positioned) | `inset-inline-start` / `inset-inline-end` |
| `border-left` | `border-inline-start` |
| `text-align: left` | `text-align: start` |
| `float: right` | `float: inline-end` |
| `border-radius: 8px 0 0 8px` | `border-start-start-radius` and friends |

The same applies in JavaScript: `getComputedStyle` returns physical values, so read `direction` once and let CSS do the work rather than branching on it in code.

Targeting a direction in a selector: use `[dir="rtl"] &` or the `:dir(rtl)` pseudo-class. `:dir()` follows the inherited direction and is the correct choice when direction can come from a parent, but check your browser support baseline before relying on it alone.

## What mirrors and what must not

| Mirror | Do not mirror |
|---|---|
| Chevrons and arrows that mean "forward" or "back" | Clocks, timers, progress that runs in real time |
| Back buttons, breadcrumb separators | Logos, brand marks, signatures |
| Progress that fills toward the reading direction | Media playback controls, sliders with a physical metaphor |
| Text alignment and list markers | Checkmarks and status ticks (they are not directional) |
| Indentation of nested items | Charts whose x-axis is time: time still runs left to right unless the data says otherwise |

Mirroring a logo is the fastest way to look careless to an Arabic reader.

## Mixed Arabic, Latin and numbers

Arabic text with Latin words, code, URLs, phone numbers and dates is the normal case, not the edge case.

- Wrap an inline Latin phrase or number in `<bdi>` or give it `dir="ltr"` so a trailing punctuation mark does not jump to the wrong end.
- Phone numbers, IBANs, order ids and code should render LTR. `unicode-bidi: isolate` on the element holding them, not on the whole paragraph.
- Decide numerals once for the product: Western digits (0-9) or Eastern Arabic (٠-٩). Mixing them inside one flow reads as a bug. The choice is a product decision, not a font accident: `font-variant-numeric` and a locale-aware formatter keep it consistent.
- Currency: `12.50 EGP` reads fine in Arabic text; `EGP 12.50` at the start of an RTL line puts the currency in the visually wrong place. Put the amount first and the currency after, or use a locale formatter.

## Typography rules specific to Arabic script

- **Never letter-space Arabic.** `letter-spacing` breaks the connecting strokes and produces broken words. If a design calls for tracking, apply it to Latin only.
- **`text-transform` does nothing useful.** There are no capitals. Do not design around them.
- **Line height needs more room** than Latin at the same size: ascenders, descenders and diacritics collide. Start around 1.7 for body text and check with real diacritics.
- **Do not justify with kashida** unless you can test it; stretching is done by the renderer and often looks worse than ragged-left.
- **Font choice is a real decision.** IBM Plex Sans Arabic, Cairo, Noto Kufi Arabic and Noto Naskh Arabic are common, well-hinted options with open licences. A Latin-only font falls back per glyph and produces two scripts that do not match in weight or proportion.
- **Weight and size pairing:** Arabic at the same pixel size looks smaller than Latin because the x-height differs. Pair sizes by eye on the rendered page, not by the numbers in the type scale.
- **Bold in Arabic** has fewer weights available in many families; check the family actually ships the weights you use rather than relying on synthetic bold.

## Forms, tables and dense UI

- Field labels align to `start`; the label stays above the input in both directions, so the change is only in alignment.
- Required markers, validation icons and error text follow the field's start edge.
- Tables: keep the first column as the row identifier in both directions rather than flipping column order, and set `text-align: start` on cells. Numbers inside cells stay LTR.
- Dense dashboards: give the RTL layout its own review pass at 375 px. Truncation and ellipsis behave differently because the ellipsis sits on the other side.

## Testing checklist

1. Set `dir="rtl"` and `lang="ar"` and walk every screen: any component that looks broken here was built on physical properties.
2. Search the stylesheet for `left`, `right`, `margin-left`, `padding-right`, `text-align: left` and replace them.
3. Type a mixed string: Arabic + a Latin product name + a phone number + a URL. Check nothing reorders.
4. Check the font actually loaded: a fallback is obvious at large sizes.
5. Screenshot both directions at 375, 768 and 1440 px and compare the two, not each in isolation.
6. Run the keyboard path and the screen reader with Arabic content; focus order follows the DOM, not the visual direction, so a wrongly ordered DOM shows up here.
