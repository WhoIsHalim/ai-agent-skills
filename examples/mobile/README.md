# Mobile example

Two files that hold the decisions people get wrong on the first version of a feed and a sync layer. They type-check with `tsc --strict` against a small shim, so you can read them without installing React Native.

```bash
npx tsc --noEmit --strict --jsx react-jsx --target es2020 --moduleResolution bundler --module esnext FeedList.tsx syncQueue.ts shims.d.ts
```

| File | The failure it prevents |
|---|---|
| `FeedList.tsx` | A `ScrollView` of rows that stutters at 50 items; images decoded at full resolution; rows re-rendering because the key changes |
| `syncQueue.ts` | Writes that wait for the network; a queue that silently drops mutations on failure; a conflict resolved by whoever wrote last |

## The three numbers in `FeedList.tsx`

- `getItemLayout` with a fixed `ROW_HEIGHT` means the list can jump to any offset without measuring, which is what makes fast scrolling smooth.
- `initialNumToRender`, `maxToRenderPerBatch` and `windowSize` are set explicitly, because the defaults are tuned for a demo, not a 500-row feed.
- Image URLs request the pixel width that will be drawn (`width * PixelRatio.get()`), so a 4000 px photo is not decoded for a 72 pt thumbnail.

## What `syncQueue.ts` refuses to do

It does not resolve a conflict by overwriting. It stops, keeps the mutation queued, and surfaces the server version, because the alternative is a user losing an edit they can see on screen.
