# React Native patterns that survive production

Assumes Expo and the New Architecture (default since RN 0.76; check the current docs for your version). Everything here is about the failure modes that only show up on a real device.

## Navigation

- One router. Expo Router for new apps (file-based, deep links come free); React Navigation directly if you need custom structure.
- Model the stack as user intent, not screens: `Home > Product > Cart > Checkout` must survive a cold start from a deep link. Test that exact path with the app killed.
- Keep params small and serializable. Pass an id, fetch the record.
- Back behaviour differs: Android has a hardware back button and a predictive-back gesture; iOS has edge-swipe. Both need testing on the screen with an unsaved form.

## Lists

| Symptom | Cause | Fix |
|---|---|---|
| Jank on scroll with 200+ rows | Re-rendering every row | `React.memo` row, stable `keyExtractor`, `getItemLayout` when rows are fixed height |
| Blank flashes while scrolling | Recycling without a placeholder | Fixed row height, or `estimatedItemSize` in FlashList |
| Memory climb | Full-size images in rows | Request thumbnails at render size, cache to disk |
| Scroll position jumps | Data array identity changes on each update | Keep the array stable; update by index or use a keyed map |

Use FlashList for long or heterogeneous lists; FlatList is fine under a few hundred simple rows. Never nest a virtualized list inside a ScrollView in the same direction.

## Images

- `expo-image` for disk cache, placeholders and transitions; it decodes off the main thread.
- Serve sized variants from your image CDN (`?w=200`), not the original.
- Always set width and height (or aspect ratio) so layout does not jump.

## State

- Server state: a query cache (TanStack Query). It gives you retries, caching, background refresh and loading states you would otherwise hand-roll.
- Local UI state: `useState` and context. Add a global store only when two distant screens share mutable state.
- Persist only what you can migrate. Version the shape of anything in AsyncStorage or MMKV and write the migration path before the first release that changes it.

## Animation

- Reanimated worklets run on the UI thread; that is the only way to animate during JS work.
- Never animate `width`, `height`, `top` or `left` on a long list. Animate `transform` and `opacity`.
- Respect the OS reduce-motion setting; `AccessibilityInfo.isReduceMotionEnabled()`.

## Deep links, push and OTA

- Deep link scheme plus universal/app links, with a fallback for a device that does not have the app.
- Push: request permission with context, handle foreground, background and cold-start payloads, and de-duplicate when a notification also arrives over your socket.
- OTA updates (EAS Update, or whatever your platform offers now): pin runtime version to native binary, roll out gradually, and keep an embedded fallback bundle. A broken OTA that crashes on launch cannot be fixed by another OTA.
- Verify the current state of any managed update service before depending on it; hosted CodePush was retired with App Center, so older tutorials are wrong.

## Performance work that pays

1. Profile a release build on a low-end Android device, not a simulator.
2. Fix the biggest number first: startup, then list scroll, then screen transition.
3. Move work off the JS thread (worklets, native modules, background tasks) before micro-optimizing renders.
4. Watch memory: image caches and long-lived subscriptions are the usual leaks.
