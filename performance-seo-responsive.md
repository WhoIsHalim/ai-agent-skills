# Performance, responsive images, and search visibility

A page that looks good but loads slowly, shifts around, or cannot be found is unfinished. These checks sit next to the visual work.

## Core Web Vitals targets (measured on real users, 75th percentile)
| Metric | Good |
|---|---|
| Largest Contentful Paint (LCP) | 2.5 s or less |
| Interaction to Next Paint (INP) | 200 ms or less |
| Cumulative Layout Shift (CLS) | 0.1 or less |

Cross-checked against web.dev's Core Web Vitals guidance. Lab tools cannot measure INP (no real input); Total Blocking Time is the lab proxy.

How to hit them:
- **LCP:** serve the hero image or heading fast. Do not lazy-load the LCP image. Preload it when it is discovered late. Keep server response quick and avoid render-blocking CSS and scripts.
- **INP:** break up long JavaScript tasks, defer non-critical scripts, avoid heavy work in input handlers.
- **CLS:** always set `width` and `height` (or `aspect-ratio`) on images, video, and embeds. Reserve space for ads and late content. Load fonts with `font-display: swap` and size-matched fallbacks.

## Responsive images
- Never let an image overflow: `img { max-width: 100%; height: auto; }`.
- Density switching (same crop, sharper screens): `srcset` with `x` descriptors.
- Size switching (different layout widths): `srcset` with `w` descriptors plus an accurate `sizes` attribute.
```html
<img src="photo-800.jpg"
     srcset="photo-400.jpg 400w, photo-800.jpg 800w, photo-1600.jpg 1600w"
     sizes="(min-width: 900px) 50vw, 100vw"
     width="1600" height="900" alt="Describe the purpose of the image">
```
- Art direction (different crops per screen) and format fallback: use `<picture>` with `<source media>` and `<source type>`.
- Prefer modern formats (AVIF, WebP) with a JPEG or PNG fallback. Compress in the build step.
- Below-the-fold images: `loading="lazy"` and `decoding="async"`.

## Typography across devices
- Base body size at least 16 px. Use relative units (`rem`) so user settings work.
- Limit to two families and few weights. Self-host fonts, subset them, and preload the one used above the fold.
- Provide a system-font fallback stack so text shows immediately.

## Buttons and touch
- Visible label, clear states, focus-visible ring.
- Target size: WCAG 2.2 level AA needs at least 24 by 24 CSS px (2.5.8). Level AAA suggests 44 by 44 (2.5.5). Aim for 44 on touch.
- Leave space between adjacent targets.

## Cross-browser and device checks
- Test current Chrome, Safari (including iOS), Firefox, and Edge, plus one small Android phone.
- Check feature support (MDN compatibility tables, caniuse) before relying on a new CSS or JS feature. Use `@supports` or progressive enhancement.
- Use viewport meta: `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- Use `dvh` carefully on mobile browsers with collapsing bars. Test forms with the on-screen keyboard open.
- Test with throttled network and a mid-range CPU, not only a fast laptop.

## Search visibility basics (cross-checked with Google Search Central)
- Unique, descriptive `<title>` per page. Concise, accurate.
- A useful `<meta name="description">` (it may be used as the snippet but is not guaranteed).
- One clear `h1`, logical headings, descriptive link text (not "click here").
- Meaningful `alt` text on images and descriptive file names.
- Crawlable links (`<a href>`), a sitemap, and a correct `robots.txt`. Do not block CSS or JS the page needs.
- Canonical URL when the same content exists at several addresses.
- Mobile-friendly, HTTPS, fast pages.
- Structured data (JSON-LD) where it matches visible content, validated with a testing tool.
- Open Graph and social preview tags so shared links look right.

## Final pass
Run Lighthouse or an equivalent, check the vitals, run the accessibility checklist, test on real devices, and view the page with images and JavaScript slow or off to see what breaks.
