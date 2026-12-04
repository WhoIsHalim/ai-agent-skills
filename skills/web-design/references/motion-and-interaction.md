# Motion and interaction patterns

Motion explains change: where something came from, where it went, what just happened. If an animation does not do one of those, cut it.

## 1. Choose the tool by the job

| Job | Best tool | Notes |
|---|---|---|
| Hover, focus, small state changes | CSS transitions | Free, GPU friendly |
| Enter animation on insert or popover open | CSS `@starting-style` + `transition` | Newly available baseline, keep a no-animation fallback |
| Show and hide with `display` change | `transition-behavior: allow-discrete` + `@starting-style` | Removes JS timers |
| Scroll-linked effects (progress bar, parallax, reveal on scroll) | CSS scroll-driven animations (`animation-timeline: scroll()` / `view()`) | Newly available since Oct 2026, wrap in `@supports (animation-timeline: scroll())` |
| Page or view state change with shared elements | View Transitions API (`document.startViewTransition`) | Same-document is baseline since Oct 2025. Cross-document is still limited |
| Imperative, sequenced, interruptible animation | Web Animations API (`element.animate`) | No dependency, promise-based |
| React layout, shared element, gesture, exit animations | Motion for React (formerly Framer Motion, free and open source) | `layout`, `AnimatePresence`, springs, gestures |
| Complex timelines, SVG, scroll choreography, text splitting | GSAP (free for all users since Webflow's acquisition; check its standard license) | ScrollTrigger, Flip, SplitText |
| Smooth scrolling feel | Lenis | Use sparingly, test accessibility and anchor links |
| Vector illustration animation | Lottie (dotLottie) or Rive | Rive for interactive state machines |
| 3D | Three.js, React Three Fiber | Lazy-load, pause when off-screen |

Default stack for most sites: CSS transitions + View Transitions + one JS library (Motion for React apps, GSAP for marketing pages). Do not ship two JS animation libraries.

## 2. Rules that make motion feel professional
- **Duration:** 100 to 200 ms for feedback, 200 to 350 ms for transitions, up to 500 ms for large layout moves. Anything over 500 ms feels slow in UI.
- **Easing:** ease-out for things entering, ease-in for things leaving, ease-in-out for movement within the screen. Springs for direct manipulation (drag release, toggles).
- **Animate only `transform` and `opacity`** where possible. They run on the compositor. Animating `width`, `height`, `top`, `left`, `box-shadow` forces layout or paint.
- **Stagger** lists by 30 to 60 ms per item, cap the total under 400 ms.
- **Interruptible:** a second click mid-animation should reverse smoothly, not jump.
- **Distance:** small. 8 to 24 px translate is usually enough.
- One orchestrated moment per page beats many small flourishes.
- Never animate on every scroll item by default. Reveal once.

## 3. Respect user settings
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
Reduced motion means less motion, not no feedback: keep opacity and color changes, drop parallax, large movement, and auto-playing loops. Provide pause controls for anything moving longer than 5 seconds (WCAG 2.2.2).

## 4. Patterns with code

### Enter and exit with CSS only
```css
.toast { opacity: 1; transform: translateY(0);
  transition: opacity .2s, transform .2s, display .2s allow-discrete; }
.toast[hidden] { display: none; opacity: 0; transform: translateY(8px); }
@starting-style { .toast { opacity: 0; transform: translateY(8px); } }
```

### Popover and dialog animation
```css
[popover] { opacity: 0; transform: scale(.98);
  transition: opacity .15s, transform .15s, overlay .15s allow-discrete, display .15s allow-discrete; }
[popover]:popover-open { opacity: 1; transform: none; }
@starting-style { [popover]:popover-open { opacity: 0; transform: scale(.98); } }
```

### Scroll reveal without JS
```css
@supports (animation-timeline: view()) {
  .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 60%; }
  @keyframes rise { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
}
```
Fallback for older browsers: `IntersectionObserver` below.

### Scroll reveal with IntersectionObserver
```js
const io = new IntersectionObserver((entries) => {
  for (const e of entries) if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
}, { rootMargin: '0px 0px -10% 0px', threshold: 0.1 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
```
Content must be visible without JS: add `.js .reveal { opacity: 0 }` only after confirming JS runs.

### View transition between states
```js
function go(update) {
  if (!document.startViewTransition) return update();
  document.startViewTransition(() => update());
}
```
```css
.card-image { view-transition-name: hero; }         /* unique per page at a time */
::view-transition-old(root), ::view-transition-new(root) { animation-duration: .25s; }
```
Names must be unique among visible elements. Use `view-transition-class` for groups.

### Web Animations API
```js
const a = el.animate([{ transform: 'translateY(12px)', opacity: 0 }, { transform: 'none', opacity: 1 }],
  { duration: 220, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'both' });
await a.finished;   // cancel() or reverse() to interrupt
```

### FLIP (First, Last, Invert, Play) for layout changes
```js
const first = el.getBoundingClientRect();
el.classList.toggle('expanded');
const last = el.getBoundingClientRect();
el.animate([{ transform: `translate(${first.x-last.x}px, ${first.y-last.y}px) scale(${first.width/last.width}, ${first.height/last.height})` }, { transform: 'none' }],
  { duration: 280, easing: 'ease-out' });
```
In React use Motion's `layout` prop. In GSAP use the Flip plugin.

### Motion for React: shared layout and exit
```jsx
import { motion, AnimatePresence } from 'motion/react';
<AnimatePresence mode="popLayout">
  {open && <motion.div key="panel" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }}
    exit={{ opacity: 0, y: 8 }} transition={{ type: 'spring', stiffness: 400, damping: 32 }} />}
</AnimatePresence>
```
Respect reduced motion with `useReducedMotion()` or `<MotionConfig reducedMotion="user">`.

### GSAP ScrollTrigger pinned section (marketing pages)
```js
gsap.registerPlugin(ScrollTrigger);
gsap.timeline({ scrollTrigger: { trigger: '.story', start: 'top top', end: '+=150%', scrub: 0.6, pin: true } })
  .from('.story h2', { y: 40, opacity: 0 }).from('.story img', { scale: 1.1 }, '<');
```
Wrap in `gsap.matchMedia()` so mobile and reduced-motion users get a simpler version. Clean up (`ctx.revert()`) on unmount in frameworks.

### Micro-interactions that add value
- Button press: 1 px translate or `scale(.98)` for 80 ms.
- Success confirmation: check mark draws in (SVG `stroke-dashoffset`), 300 ms.
- Skeleton shimmer: one gradient animating `background-position`, paused under reduced motion.
- Input focus: ring grows, label floats, no layout shift.
- Drag with spring return, and a keyboard alternative.
- Number counters: only for key metrics, with the final value in the DOM from the start.
- Cursor effects (magnetic buttons, custom cursors): desktop only (`(hover: hover) and (pointer: fine)`), never hide the native cursor on forms.

### Smooth scroll (Lenis)
```js
const lenis = new Lenis({ lerp: 0.1 });
function raf(t){ lenis.raf(t); requestAnimationFrame(raf); }
requestAnimationFrame(raf);
```
Disable for reduced motion. Verify keyboard scrolling, anchor links, and in-page search still work. Skip it on app-like pages.

## 5. Performance and debugging
- Use the browser Performance panel and "Rendering > Paint flashing". Look for long frames over 16.7 ms.
- Promote with `will-change: transform` only on the element about to animate, and remove it after.
- Avoid animating large blurred or filtered surfaces (`filter`, `backdrop-filter`) over big areas.
- Keep animation JS off the main thread's critical path: do not start heavy animation libraries before first paint. Dynamic-import below-the-fold animation code.
- Cumulative Layout Shift: animate with `transform`, never by changing layout properties on already visible content.
- Test on a mid-range Android phone with CPU throttling.

## 6. Accessibility of interaction
- Every pointer interaction has a keyboard path (drag becomes up/down buttons, WCAG 2.5.7).
- Focus management: move focus to new content after route changes, return focus after closing overlays.
- Do not trap or hijack scroll. Do not auto-advance carousels without a pause control.
- Do not use flashing content faster than 3 times per second.
