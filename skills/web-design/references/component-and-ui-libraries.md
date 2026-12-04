# Component, styling, and UI libraries: what to pick and when

Facts below were checked against each project's own site or the web platform status pages in December 2026. Libraries move fast: re-check the project docs before committing to a major choice.

## 1. Pick the layer you need

| Need | Choose | Why | Avoid when |
|---|---|---|---|
| Accessible behavior (focus, keyboard, ARIA, positioning) with your own look | Headless primitives: Radix Primitives, Base UI, React Aria Components | Behavior is the hard part. Styling is yours | You only need a button and a card |
| Fast, good-looking app UI you fully own | shadcn/ui (copies component source into your repo, built on Radix, Base UI or React Aria, styled with Tailwind) | No runtime dependency lock-in, edit anything | You need a design system maintained by someone else, or you are not on React |
| Ready-made themed kit | MUI, Mantine, Chakra, Ant Design | Full kit, forms, data display | Brand needs a distinctive look: you will fight the theme |
| Utility-first CSS | Tailwind CSS | Fast iteration, consistent tokens, small output | Team dislikes long class lists; content-heavy sites where plain CSS is simpler |
| Zero-runtime typed CSS | vanilla-extract, Panda CSS, CSS Modules | No runtime cost, scoping | Rapid prototyping |
| Framework-free / progressive | Native HTML + CSS, `<dialog>`, Popover API, small web components (Lit) | Lowest JS, longest shelf life | Complex widgets (comboboxes, date pickers) |

Rules of thumb:
- **Do not hand-build** comboboxes, menus, dialogs with focus traps, date pickers, tabs, or tooltips. Use a primitive library. These are where accessibility bugs live.
- Choose **one** primitive family per project. Mixing causes inconsistent focus and portal behavior.
- shadcn/ui: since mid 2026 its CLI can initialize on Base UI, Radix, or React Aria (check `ui.shadcn.com` for the flag syntax). Existing Radix projects are not deprecated.
- Compose, do not wrap blindly: expose `className`, forward `ref`, and use `asChild`/render-prop patterns where the library supports them.

## 2. Specific jobs

| Job | Good options | Notes |
|---|---|---|
| Icons | Lucide, Phosphor, Heroicons, Tabler; SVG sprites for fixed sets | Tree-shakeable, consistent stroke. Do not mix icon families |
| Forms and validation | React Hook Form + Zod (or Valibot); TanStack Form; native constraint validation for simple forms | Share one schema between client and server |
| Data tables | TanStack Table (headless) + virtualization (TanStack Virtual) for 1k+ rows; AG Grid for spreadsheet-grade needs | Do not render 10k DOM rows |
| Server state | TanStack Query, SWR | Caching, retries, background refresh |
| Client state | Local state first, then Zustand, Jotai, or Redux Toolkit for large apps | Do not store server data in global stores |
| Charts | Recharts (simple), visx or D3 (custom), ECharts (heavy dashboards), uPlot (huge time series) | Always give a text or table alternative |
| Toasts | Sonner, react-hot-toast | `role="status"`, no critical info only in a toast |
| Date and time | Native `Intl.DateTimeFormat`, Temporal polyfill when needed, date-fns, Day.js | Avoid Moment in new code |
| Rich text | TipTap, Lexical, ProseMirror | Sanitize output |
| Drag and drop | dnd-kit, native HTML drag for simple cases | Provide keyboard alternatives |
| Command palette | cmdk | Pair with shadcn/ui |
| Maps | MapLibre GL (open), Leaflet (simple), Google Maps | Mind tile licensing |
| 3D | Three.js with React Three Fiber | Lazy-load; provide a static fallback |
| Fonts | Fontsource or self-hosted subsets; variable fonts | Preload only the above-the-fold face |
| Animation | See `motion-and-interaction.md` | |

## 3. CSS architecture choices

- **Tailwind:** define tokens in the theme (colors, spacing, fonts) so utilities stay on-system. Extract repeated patterns into components, not `@apply` piles. Use the `group`, `peer`, and `has-*` variants for state styling without JS.
- **CSS Modules or vanilla CSS with custom properties:** best for content sites and long-lived code. Use `@layer` to control the cascade (`reset, base, components, utilities`).
- **CSS-in-JS with runtime** (styled-components, Emotion): runtime cost and server-component friction. Prefer zero-runtime options for new work.
- Keep a single source of truth for tokens (JSON, then generate CSS variables and Tailwind theme with a tool such as Style Dictionary).

## 4. Native platform features you can use now (status per web-platform-dx features explorer, Dec 2026)

| Feature | Status | Use for |
|---|---|---|
| Container queries | Widely available | Component-level responsiveness |
| `:has()` | Widely available | Parent state styling (`label:has(input:checked)`), form validation styles |
| `<dialog>` | Widely available | Modals with built-in focus management and `::backdrop` |
| Popover API (`popover`, `popovertarget`) | Newly available | Menus, tooltips, non-modal overlays without JS toggles |
| `@starting-style` | Newly available | Enter animations for elements and popovers |
| Same-document View Transitions | Baseline newly available since Oct 2025 | Page and state transitions in SPAs |
| Scroll-driven animations (`animation-timeline`) | Newly available since Oct 2026 | Scroll reveals and progress bars with no JS |
| `field-sizing: content` | Newly available | Auto-growing textareas |
| CSS Anchor Positioning | Limited availability | Tooltips and popovers anchored to elements: use with a fallback or a positioning library (Floating UI) |
| Cross-document View Transitions | Limited availability | Multi-page transitions: progressive enhancement only |

"Newly available" means supported in all major engines but not yet in older installed versions: use `@supports` and keep a fallback for important behavior.

## 5. Selection checklist
1. What is the team's framework? Choose libraries native to it.
2. Bundle cost: check on Bundlephobia or your bundler's analyzer. Lazy-load anything over ~30 KB gzipped that is not above the fold.
3. Accessibility: does the library document keyboard and screen reader behavior?
4. Maintenance: recent releases, issue response, bus factor, license.
5. Exit cost: can you replace it in a day? Wrap third-party widgets behind your own component API.
